<template>
    <div class="form">

    <div class="container form-card">
            <h1>Edit Question</h1>
    <p class="info-msg" style="color: #555; font-size: 14px; margin-bottom: 10px;">
      Leave any field blank if you don't want to update that part of the question.
    </p>
    <form @submit.prevent="editQuestion">
        
         <label class="form-label">Statement</label>
        <input class="form-control" type="text" v-model="question_statement">

        <label class="form-label">Option 1</label>
        <input class="form-control" type="text" v-model="option1">

        <label class="form-label">Option 2</label>
        <input class="form-control" type="text" v-model="option2">

        <label class="form-label">Option 3</label>
        <input class="form-control" type="text" v-model="option3">
        
        <label class="form-label">Option 4</label>
        <input class="form-control" type="text" v-model="option4">

        <label class="form-label">Correct Option</label>
        <select class="form-select custom-input" v-model="correct_option" required>
         <option :value="null">No Change</option>  
        <option value="1">Option 1</option>
        <option value="2">Option 2</option>
        <option value="3">Option 3</option>
        <option value="4">Option 4</option>
        </select>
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
            question_statement:'',
            option1:'',
            option2:'',
            option3:'',
            option4:'',
            correct_option:null,
            isLoading:false,
            question_id:this.$route.params.questionId
        }

    },
    methods:{
        editQuestion(){
            this.isLoading=true
            fetch(`http://localhost:5000/flaskapi/edit-question/${this.question_id}`,{
                method:'PUT',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
                body:JSON.stringify({
                    question_statement:this.question_statement,
                    option1:this.option1,
                    option2:this.option2,
                    option3:this.option3,
                    option4:this.option4,
                    correct_option:this.correct_option,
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
.custom-input{
    border: 1px solid black;
    border-radius: 5px;
    padding: 8px;
    font-size: 1rem;
    margin-bottom: 10px;
}
</style>