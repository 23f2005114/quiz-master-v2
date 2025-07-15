<template>
    <div>
        <AdminHeader/>
    
     

     
     <div v-for="quiz in quizzes" :key="quiz.title" class="contain position-relative">
        <h1 class="text-uppercase" style="text-align:center ">{{quiz.title}}</h1>
        <p>Chapter {{ quiz.chapter_id }}</p>
        <p>On {{ quiz.date_of_quiz }}</p>
         <i class="bi bi-trash-fill text-danger position-absolute top-0 end-0 m-3" role="button"
         @click="deleteQuiz(quiz.id)" title="Delete Quiz"></i>
    <table class="table table-light">

  <thead>

    <tr>
      
      <th scope="col">Question Title</th>
      <th scope="col">Option 1</th>
      <th scope="col">Option 2</th>
      <th scope="col">Option 3</th>
      <th scope="col">Option 4</th>
      <th scope="col">Correct Option</th>
      <th scope="col">Action</th>

    </tr>
  </thead>
  <tbody>
  

    <tr v-for="question in quiz.questions " :key="question.question_statement">
      
      <td>{{question.question_statement}}</td>
      <td>{{question.option1}}</td>
      <td>{{question.option2}}</td>
      <td>{{question.option3}}</td>
      <td>{{question.option4}}</td>
      <td>{{question.correct_option}}</td>
      
        <td><div class="d-flex gap-2" style="flex-wrap: nowrap;"><router-link :to="{name:'edit-question',params:{questionId:question.id}}"><button style="margin-bottom:10px; white-space: nowrap; padding: 6px 12px;"  class="btn btn-outline-primary fw-bold" >Edit</button></router-link> 
           <button @click="deleteQuestion(question.id)" style="margin-bottom:10px; white-space: nowrap; padding: 6px 12px;"  class="btn btn-outline-danger fw-bold" >Delete</button></div></td>
    </tr>



  

  </tbody>
</table>
       
              <router-link :to="{name:'add-question',params:{quizId:quiz.id}}"><button class="btn btn-dark fw-bold">Question +</button></router-link>
         
    </div>
    <router-link :to="{name:'add-quiz'}" class="add-quiz-btn"><button  style="margin:20px" class="btn btn-dark fw-bold"> Quiz +</button></router-link>
    </div>
</template>

<script>
import AdminHeader from './AdminHeader.vue'
export default{
    components:{AdminHeader},
    data(){
      return{
        quizzes:[]
      }
    },
    methods:{
        getQuizzes(){
             fetch('http://localhost:5000/flaskapi/get-quizzes-questions',{
                method:'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
             }).then((response)=>{
                if(response.ok){
                    return response.json()
                }
             }).then((data)=>{
                this.quizzes=data;
             }).catch(error=>{
                console.log(error)
             })
        },
        
        deleteQuestion(question_id){
          fetch(`http://localhost:5000/flaskapi/delete-question/${question_id}`,{
            method:'DELETE',
            headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }

          }).then(async (response)=>{
            const data=await response.json()
            if(response.ok){
                 this.$root.dialogBox(data.message);
            }else{
              this.$root.dialogBox(data.message);
            }
          }).catch(error=>{
            console.log(error)
          })
          this.getQuizzes()
        },
        deleteQuiz(quiz_id){
            fetch(`http://localhost:5000/flaskapi/delete-quiz/${quiz_id}`,{
            method:'DELETE',
            headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }

          }).then(async (response)=>{
            const data=await response.json()
            if(response.ok){
                this.$root.dialogBox(data.message);
            }
          }).catch(error=>{
            console.log(error)
          })
          this.getQuizzes()
        },
        
        
    },
    mounted(){
       this.getQuizzes()
    }
}


</script>

<style scoped>

.contain {
    background-color: #e6f7ff ; 
    border-radius: 30px;
    border: 2px solid black;
    padding: 20px;
    margin: 10px ;
    max-width: 100%;
    box-shadow: 3px 3px 10px rgba(0, 0, 0, 0.1);
    display: inline-flex;
    flex-direction: column;
    justify-content:center;
    align-items: center;
    
    


}
 h1{
   text-align:center;
   font-weight:bold;
   font-size:32px

}
 .table {
    width: 100%;
     overflow-x: auto;
    border: 1px solid black;
    border-collapse: collapse;


}


.table tbody tr:hover {
  background-color: #f9f9f9;
}

 .table th, .table td {
  padding: 15px;
  border: 1px solid #ccc;
  text-align: left;
  white-space: normal;       
  word-break: break-word;     
  vertical-align: top;
}
.bi-trash-fill:hover {
  transform: scale(1.1);
  transition: transform 0.2s ease-in-out;
}
.add-quiz-btn {
  position: fixed;
  bottom: 20px;
  left: 20px;
  z-index: 1000;
}
button {
    width: auto;
   
    padding: 8px;
    font-size: 1rem;
    transition: transform 0.3s ease-in-out;

}

button:hover {
   transform: scale(1.1);
}

.contain:hover {
  transform: scale(1.02);
  transition: transform 0.2s ease-in-out;
}
.table th{
  text-align: center;
}
</style>