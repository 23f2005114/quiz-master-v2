<template>
    <div>
    <h1>New Subject</h1>

    <form @submit.prevent="addSubject">
        <p v-if="isLoading">LOADING.....</p>
        <label>Subject Name</label>
        <input type="text" v-model="name">
        <label>Subject Description</label>
        <input type="text" v-model="description">
        <button>Add</button>
    </form>
    </div>
</template>

<script>
export default{
    data(){
        return{
            name:'',
            description:'',
            isLoading:false,
        }

    },
    methods:{
        addSubject(){
            fetch('http://localhost:5000/flaskapi/add-subject',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
                body:JSON.stringify({
                    name:this.name,
                    description:this.description,
                })
            }).then(async (response)=>{
                this.isLoading=false;
                const data=await response.json();
                if(response.ok){
                  
                     this.$root.dialogBox(data.message);
                   this.$router.push("/admin");
                   
                }
                else{
                    this.message=data.message;
                     this.$root.dialogBox(data.message);
                }
            })
            .catch(error=>{
                console.log(error);
            })
        }
    }
}

</script>