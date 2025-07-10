<template>
   <UserHeader/>
    <div>
   <br>
        <div class="score" v-if="scores.length>0">
    <h1 style="text-align:center">Quiz Attempts</h1>
    <div class="container">

    <table class="table table-light">

  <thead>

    <tr>
      <th scope="col">SR No.</th>
      <th scope="col">Quiz Title</th>
      <th scope="col">Quiz Date</th>
      <th scope="col">Final Score</th>
      <th scope="col">Action</th>

    </tr>
  </thead>
  <tbody>
  


    <tr v-for="(score,index) in scores" :key="score.title">
      <td>{{index+1}}</td>
        <td>{{score.title}}</td>
      <td>{{score.date_of_quiz}}</td>
      

      <td>{{score.total_score}}/{{score.out_of}}</td>
      <td><router-link  :to="{ name: 'user-review', params: { quizId: score.quiz_id } }">
              <button class="btn btn-sm btn-outline-primary ms-2">View Answer key</button>
            </router-link>
      </td>

    </tr>




  </tbody>
</table>

  
</div>
    </div>
    <div style="text-align:center" v-else>
   
        <p style="color:red">No Quizzes Attempted Yet</p>
       
  </div>
    </div>
</template>


<script>
import UserHeader from './UserHeader.vue';

export default{
    components:{UserHeader},
    data(){
        return{
        scores:[]
        }
    },
     methods:{
        getScores(){
          fetch('http://localhost:5000/flaskapi/get-scores', {
                method: 'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
            }).then((response) => {
                if (response.ok) {
                    return response.json()
                }
            }).then((data) => {
                this.scores=data;
            }).catch(error => {
                console.log(error)
            })
        }
     },
     created(){
        this.getScores()
     }
}

</script>