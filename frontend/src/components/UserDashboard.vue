<template>
    <div>
        <UserHeader/>

        <h1 style="text-align:center">{{ heading }}</h1>
        <div v-if='subjects.length > 0'>

            <ul>
                <!-- {%for i in subjects%} -->
                <li v-for="subject in subjects" :key="subject.name">
                    <div>
                        <div>
                            <h2><a @click.prevent="getChapters(subject.id)" href="#">{{ subject.name }}</a></h2>
                        </div>

                        <p>{{ subject.description }}</p>
                    </div>
                </li>
                <!-- {%endfor%} -->
            </ul>
        </div>

        <!-- {%elif chapters%} -->
        <div v-else-if="chapters.length > 0 " class="elements" >

            <ul>
                <!-- {%for i in chapters%} -->
                <li v-for="chapter in chapters" :key="chapter.name">
                    <div>
                        <h2><a @click.prevent="getQuizzes(chapter.id)" href="#">{{ chapter.name }}</a></h2>
                        <p>{{ chapter.description }}</p>
                    </div>
                </li>
                <!-- {%endfor%} -->
            </ul>
        </div>

        <!-- {%elif quizzes and questions%} -->
        <div v-else-if="quizzes.length > 0 " class="quiz">


            <br>
            <div class="container">
                <table class="table table-light">

                    <thead>

                        <tr>
                            <th scope="col">Quiz ID</th>
                            <th scope="col">Title</th>
                            <th scope="col">No of questions</th>
                            <th scope="col">Scheduled Date</th>
                            <th scope="col">Duration(hh:mm)</th>
                            <th scope="col">Action</th>

                        </tr>
                    </thead>
                    <tbody>

                        <!-- {% for i in range(0, quizzes|length) %} -->


                        <tr v-for="(quiz, index) in quizzes" :key="quiz.title">
                            <td>{{ quiz.id }}</td>
                            <td>{{ quiz.title }}</td>
                            <td>{{ noOfQuestions[index] }}</td>
                            <td>{{ quiz.date_of_quiz }}</td>
                            <td>{{ quiz.time_duration }}</td>
                            <td>
                                <router-link v-if="isToday(quiz.date_of_quiz)" :to="{ name: 'user-attempt-quiz', params: { quizId: quiz.id } }">
                                    <button class="btn btn-success">Start Quiz</button>
                                </router-link>

                                <button v-else class="btn btn-secondary" disabled>
                                    Start Quiz
                                </button>
                            </td>
                        </tr>



                        <!-- {%endfor%} -->

                    </tbody>
                </table>
            </div>
        </div>
       
        
        <div v-else>
            <br>
        <h2 style="text-align:center">{{message}}</h2>
       <br>
       </div>
       

        <button v-if="current !== 'subjects'" @click="goBack" class="btn btn-warning">⬅ Back</button>

        <button @click="logOut">LogOut</button>
    </div>
</template>

<script>
import UserHeader from './UserHeader.vue';

export default {
   components:{UserHeader},
    data() {
        return {
            current:'subjects',
            heading: 'Subjects Available',
            subjects: [],
            chapters: [],
            quizzes: [],
            noOfQuestions: [],
            message: ''
        }


    },
    methods: {

        getSubjects() {
            fetch('http://localhost:5000/flaskapi/get-subjects', {
                method: 'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
            }).then((response) => {
                if (response.ok) {
                    return response.json()
                }
            }).then((data) => {
                if(data.length>0){
                this.subjects = data;
                }
                else{
                    this.message="No Subjects Found"
                }
            }).catch(error => {
                console.log(error)
            })
        },
        getChapters(subject_id) {
            this.lastSubjectId = subject_id;
            this.subjects = [];
            this.quizzes = [];
            this.noOfQuestions = [];
            this.message = "";
            this.heading = "Chapters under this subject";
            this.current="chapters"
            fetch(`http://localhost:5000/flaskapi/choose-subject/${subject_id}`, {
                method: 'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
            }).then((response) => {
                if (response.ok) {
                    return response.json()
                }
            }).then((data) => {
                if(data.length>0){
                this.chapters = data;
                }else{
                    this.message="No chapters under this subject"
                }
            }).catch(error => {
                console.log(error)
            })
        },
        getQuizzes(chapter_id) {
            this.heading = "Upcoming quizzes for this chapter"
            this.chapters = [];
            this.subjects = [];
            this.current="quizzes"

            fetch(`http://localhost:5000/flaskapi/choose-chapter/${chapter_id}`, {
                method: 'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
            }).then((response) => {
                if (response.ok) {
                    return response.json()
                }
            }).then((data) => {
                if(data.quizzes.length>0){
                this.quizzes = data.quizzes;
                this.noOfQuestions = data.no_of_questions
                }
                else{
                    this.message="No upcoming quizzes for this chapter!! Go the scores tab to view your past attempts"
                }

            }).catch(error => {
                console.log(error)
            })
        },
        isToday(dateString) {
            const quizDate = new Date(dateString);
            const today = new Date();
            return (
                quizDate.getFullYear() === today.getFullYear() &&
                quizDate.getMonth() === today.getMonth() &&
                quizDate.getDate() === today.getDate()
            );
},
        logOut() {
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/");
        },
        goBack() {
            if (this.current === 'quizzes') {
            this.current = 'chapters';
            this.quizzes = [];
            this.noOfQuestions = [];
            this.message = '';
            
            this.getChapters(this.lastSubjectId);
            
        } else if (this.current === 'chapters') {
            this.current = 'subjects';
            this.chapters = [];
            this.message = '';
            this.getSubjects();
            this.heading="Subjects Available"
        }


        
    },
    
    },
    created() {
            this.getSubjects();
            
        }
}

</script>

<style scoped>
ul {
    list-style-type: none;
    padding: 0;
}

h2 a {
    text-decoration: none;
    color: #000;
}
</style>