<template>
    <div>
        <div class="review-container">
    <h1>Review: {{title}}</h1>
    <p><strong>Attempted On: </strong>{{attempted_on}}</p>
    <p><strong>Submit Time: </strong>{{submit_time}}</p>
    <p><strong>Score: </strong>{{total_score}}/{{ out_of }}</p>
    <hr>
    <h2>Answer Key</h2>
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
.question-box {
  background: #f8f9fa;
  padding: 15px;
  margin-bottom: 15px;
  border-radius: 6px;
}

</style>