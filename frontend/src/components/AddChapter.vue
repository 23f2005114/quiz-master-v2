<template>
    <div>
    <h1>New Chapter</h1>

    <form @submit.prevent="addChapter">
        <p v-if="isLoading">LOADING.....</p>
        <label>Chapter Name</label>
        <input type="text" v-model="name">
        <label>Chapter Description</label>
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
            subject_id:this.$route.params.subjectId
        }

    },
    methods:{
        addChapter(){
            fetch(`http://localhost:5000/flaskapi/add-chapter/${this.subject_id}`,{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
                body:JSON.stringify({
                    name:this.name,
                    description:this.description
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