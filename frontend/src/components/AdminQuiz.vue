<template>
    <div>
        <AdminHeader/>
    <h1>
        Quizzes
       
    </h1>
     <button @click="logOut" >LogOut</button>

     <router-link :to="{name:'add-quiz'}"><button style="margin:20px" class="btn btn-dark"> Quiz +</button></router-link>
     <div v-for="quiz in quizzes" :key="quiz.title">
        <h1 class="text-uppercase" style="text-align:center ">{{quiz.title}} Chapter Number: {{ quiz.chapter_id }}</h1>
         <button @click="deleteQuiz(quiz.id)" class="custom-button btn btn-outline-danger" >Delete</button>
    <table class="table table-light">

  <thead>

    <tr>
      
      <th scope="col">Question Title</th>
      
      <th scope="col">Action</th>

    </tr>
  </thead>
  <tbody>
  <!-- {%for a in chapters[i.id]%} -->


    <tr v-for="question in quiz.questions " :key="question.question_statement">
      
      <td>{{question.question_statement}}</td>
      
        <td><div class="d-flex gap-2"><router-link :to="{name:'edit-question',params:{questionId:question.id}}"><button style="margin-bottom:10px"  class="custom-button btn btn-outline-primary" >Edit</button></router-link> 
           <button @click="deleteQuestion(question.id)" class="custom-button btn btn-outline-danger" >Delete</button></div></td>
    </tr>



  

  </tbody>
</table>
       
              <router-link :to="{name:'add-question',params:{quizId:quiz.id}}"><button class="custom-button btn btn-dark">Question +</button></router-link>
         
    </div>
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