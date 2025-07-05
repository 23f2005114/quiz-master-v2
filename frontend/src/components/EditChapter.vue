<template>
    <div>
    <h1>Edit Chapter</h1>

    <form @submit.prevent="editChapter">
        <p v-if="isLoading">LOADING.....</p>
        <label>Chapter Name</label>
        <input type="text" v-model="name">
        <label>Chapter Description</label>
        <input type="text" v-model="description">
        <button>Edit</button>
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
            chapter_id:this.$route.params.chapterId
        }

    },
    methods:{
        editChapter(){
            fetch(`http://localhost:5000/flaskapi/edit-chapter/${this.chapter_id}`,{
                method:'PUT',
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