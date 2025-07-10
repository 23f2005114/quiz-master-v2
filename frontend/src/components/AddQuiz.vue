<template>
    <div class="form">
        <div class="container form-card">
    <h1>New Quiz</h1>

    <form @submit.prevent="addQuiz">
        
        <label class="form-label">Chapter ID</label>
        <input class="form-control" type="number" v-model="chapterId">

        <label class="form-label">Quiz Title</label>
        <input class="form-control" type="text" v-model="title">

        <label class="form-label">Date Of Quiz</label>
        <input  class="form-control" type="date" v-model="date">

        <label class="form-label">Time Duration (HH:MM)</label>
        <input  class="form-control" type="time" v-model="time">

        <label class="form-label">Remarks</label>
        <input class="form-control" type="text" v-model="remarks">

       <button  :disabled="isLoading" class="btn btn-primary">
                <span v-if="isLoading">
                   <div class="spinner-border spinner-border-sm text-light me-2" role="status"></div>
                   Loading
                </span>
               <span v-else>
                   Add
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
            chapterId:null,
            title:'',
            date:null,
            time:null,
            remarks:'',
            isLoading:false,
        }

    },
    methods:{
        addQuiz(){
            this.isLoading=true
            fetch('http://localhost:5000/flaskapi/add-quiz',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
                body:JSON.stringify({
                    chapter_id:this.chapterId,
                    title:this.title,
                    date_of_quiz:this.date,
                    time_duration:this.time,
                    remarks:this.remarks,
                })
            }).then(async (response)=>{
                this.isLoading=false;
                const data=await response.json();
                if(response.ok){
                  
                    this.$root.dialogBox(data.message);
                   this.$router.push("/admin/quiz");
                   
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
  border: 3px solid #81BFDA;
}

h1 {
  font-size: 2.5rem;
  

  text-align: center;
  font-weight: bold;
  margin-bottom: 30px;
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