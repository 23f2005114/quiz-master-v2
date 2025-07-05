<template>
    <div>
        <h1>{{ title }}</h1>
        <p class="warning">Complete the quiz before time runs out!</p>
        <p class="warning">ALL THE BEST 😊</p>
        <h2 class="time">Time Left: <span>{{ formattedTimer }}</span></h2>
        <hr />
        <div v-if="currentQuestion">
            <p class="qno"><strong>Q {{ qIndex + 1 }}/{{ count }}</strong></p>
            <p class="question">{{ currentQuestion.question_statement }}</p>

            <div>
                <div v-for="(option, index) in options" :key="index">
                    <input type="radio" :value="index + 1" v-model="selectedOption" />
                    {{ index+1+") "+option }}
                </div>
                <div v-if="feedback !== null">
                    <p :class="feedback ? 'text-success' : 'text-danger'">
                        {{ feedback ? "Correct!" : "Wrong answer" }}
                    </p>
                </div>

                <button class="btn btn-outline-primary" @click="checkAnswer"
                    :disabled="!selectedOption || feedback !== null">
                    Check Answer
                </button>

                <button class="btn btn-success ms-2" @click="goNext" :disabled="feedback === null">
                    {{ qIndex === count - 1 ? "Submit Quiz" : "Next" }}
                </button>


            </div>

        </div>
    </div>
</template>







<script>
export default {
    data() {
        return {
            qIndex: 0,
            questions: [],
            quizId: this.$route.params.quizId,
            count: 0,
            timeDuration: '',
            date: '',
            title: '',
            timer: 0,
            interval: null,
            selectedOption: null,
            feedback: null,
            answers: []

        }
    },
    created() {
        this.getQuestions()
        this.quizDetails()
    },
    methods: {
        getQuestions() {
            fetch(`http://localhost:5000/flaskapi/get-questions/${this.quizId}`, {
                method: 'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
            }).then((response) => {
                if (response.ok) {
                    return response.json()
                }
            }).then((data) => {

                this.questions = data;
                this.count = this.questions.length
                console.log(this.questions)

            }).catch(error => {
                console.log(error)
            })
        },
        quizDetails() {
            fetch(`http://localhost:5000/flaskapi/get-quiz/${this.quizId}`, {
                method: 'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
            }).then((response) => {
                if (response.ok) {
                    return response.json()
                }
            }).then((data) => {

                this.title = data[0].title
                this.date = data[0].date_of_quiz
                this.timeDuration = data[0].time_duration
                console.log(this.timeDuration)
                this.startTimer();

            }).catch(error => {
                console.log(error)
            })
        },

        startTimer() {
            const [hours, minutes] = this.timeDuration.split(':').map(Number);
            this.timer = (hours * 3600) + (minutes * 60);
            this.interval = setInterval(() => {
                this.timer--;
                if (this.timer <= 0) {
                    clearInterval(this.interval);
                    
                }
            }, 1000);
        },
        checkAnswer() {
            fetch('http://localhost:5000/flaskapi/check-answer', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
                body: JSON.stringify({
                    question_id: this.currentQuestion.id,
                    selected_option: this.selectedOption,

                })
            }).then(async (response) => {

                const data = await response.json();
                if (response.ok) {

                    this.feedback = data.correct
                    this.answers.push({
                        correct: data.correct,
                    });

                }

            })
                .catch(error => {
                    console.log(error);
                })
        },
        submitQuiz() {
            fetch(`http://localhost:5000/flaskapi/submit-quiz/${this.quizId}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
                body: JSON.stringify({
                    answers: this.answers,
                })
            }).then(async (response) => {

                await response.json();
                if (response.ok) {

                    this.$root.dialogBox("Submission Successfull! Click OK to view scores");
                   
                    this.$router.push('/user/scores')

                }

            })
                .catch(error => {
                    console.log(error);
                })
        },
        goNext() {
            if (this.qIndex === this.count - 1) {
                this.submitQuiz();
            } else {
                this.qIndex++;
                this.selectedOption = null;
                this.feedback = null;
            }





        }
    },
        computed: {
            currentQuestion() {
                return this.questions[this.qIndex];
            },
            options() {
                return [
                    this.currentQuestion.option1,
                    this.currentQuestion.option2,
                    this.currentQuestion.option3,
                    this.currentQuestion.option4,
                ];
            },


            formattedTimer() {
                const h = String(Math.floor(this.timer / 3600)).padStart(2, "0");
                const m = String(Math.floor((this.timer % 3600) / 60)).padStart(2, "0");
                const s = String(this.timer % 60).padStart(2, "0");
                return `${h}:${m}:${s}`;
            },


        }
    }
</script>


<style scoped>
.warning {
    color: darkred;
    font-weight: bold;
}

.options {
    margin-top: 10px;
}
</style>