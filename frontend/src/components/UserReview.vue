<template>
    <div>
        <div class="review-container">
        <br>
    <h2>Review: {{title}}</h2>
    <p><strong>Attempted On: </strong>{{attempted_on}}</p>
    <p><strong>Submit Time: </strong>{{submit_time}}</p>
    <p><strong>Score: </strong>{{total_score}}/{{ out_of }}</p>
    <hr>
    <h3>Answer Key</h3>
    <div v-for="(question,index) in questions" :key="question.question_statement" class="question-box">
      <p><strong>Q{{index+1}}: </strong>{{question.question_statement}}</p>
      <ul style="list-style: none;">
        <li v-for="(option, index) in question.options" :key="index"> {{  index+1+") "+option }} {{ index+1===question.correct_option? "✅":"❌" }}</li>
      </ul>
    </div>

    <router-link :to="{name:'user-scores'}"><button class="btn btn-primary mt-3">Back</button></router-link>
  </div>
    </div>
</template>


<script>
export default{
    data(){
        return{
        quiz_id:this.$route.params.quizId,
        title:'',
        questions:[],
        attempted_on:null,
        submit_time:null,
        total_score:null,
        out_of:null
    }

    },
    methods:{
        getReview(){
          fetch(`http://localhost:5000/flaskapi/get-review/${this.quiz_id}`, {
                method: 'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
            }).then((response) => {
                if (response.ok) {
                    return response.json()
                }
            }).then((data) => {
                this.questions=data.questions;
                this.title=data.title
                this.attempted_on=data.attempted_on
                this.submit_time=data.submit_time
                this.total_score=data.total_score
                this.out_of=data.out_of

            }).catch(error => {
                console.log(error)
            })
        }

    },
    created(){
        this.getReview()
    }
}
</script>

<style scoped>
.review-container {
  max-width: 800px;
  margin: 30px auto;
  background-color: #ffffff;
  padding: 30px;
  border-radius: 10px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.05);
  
}
.review-container h2 {
  font-size: 2rem;
  font-weight: 700;
  color: #34495e;
  margin-bottom: 20px;
 
}


.question-box {
  background: #f0f8ff;
  padding: 20px;
  margin-bottom: 20px;
  border-radius: 8px;
  border: 1px solid #d0e7ff;
  width: auto;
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

</style>