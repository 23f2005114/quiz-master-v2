<template>
    <div class="form">
    
    <div class="container form-card">
    <h1>Edit Chapter</h1>
        <p class="info-msg" style="color: #555; font-size: 14px; margin-bottom: 10px;">
      Leave any field blank if you don't want to update that part of the chapter.
    </p>
    <form @submit.prevent="editChapter">
       
        <label class="form-label">Name</label>
        <input class="form-control" type="text" v-model="name">
        <label class="form-label"> Description </label>
        <input  class="form-control" type="text" v-model="description">
        <button  :disabled="isLoading" class="btn btn-primary">
                <span v-if="isLoading">
                   <div class="spinner-border spinner-border-sm text-light me-2" role="status"></div>
                   Loading
                </span>
               <span v-else>
                   Edit
                </span>
            </button>
    </form>
    </div>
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
            this.isLoading=true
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

<style scoped>
.form {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  
  padding: 20px;
}

.form-card {
  background: white;
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0px 5px 15px rgba(0, 0, 0, 0.2);
  width: 100%;
  max-width: 600px;
  border: 3px solid #841a82 ;
}

h1 {
  font-size: 2.5rem;
  

  text-align: center;
  font-weight: bold;
  margin-bottom: 10px;
}
button {
  width: 100%;
  padding: 10px;
  margin-top: 10px;
  font-size: 1rem;
  transition: transform 0.3s ease-in-out;
}

button:hover {
  transform: scale(1.05);
}
input {
    border: 1px solid black;
    border-radius: 5px;
    padding: 8px;
    font-size: 1rem;
    margin-bottom: 10px;
    
}

</style>