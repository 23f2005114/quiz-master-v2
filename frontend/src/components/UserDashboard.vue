<template>
    <UserHeader/>
    
    <div class="user">
        
        <h1 style="text-align:center">{{ heading }}</h1>
        <div v-if='subjects.length > 0' class="elements">

            <ul>
              
                <li v-for="subject in subjects" :key="subject.name">
                    <div>
                        <div>
                            <h2><a @click.prevent="getChapters(subject.id)" href="#">{{ subject.name }} <span><p>{{ subject.description }}</p></span></a></h2>
                        </div>

                        
                    </div>
                </li>
               
            </ul>
        </div>

       
        <div v-else-if="chapters.length > 0 " class="elements" >

            <ul>
               
                <li v-for="chapter in chapters" :key="chapter.name">
                    <div>
                        <h2><a @click.prevent="getQuizzes(chapter.id)" href="#">{{ chapter.name }} <span><p>{{ chapter.description }}</p></span></a></h2>
                        
                    </div>
                </li>
              
            </ul>
        </div>

       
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



                      

                    </tbody>
                </table>
            </div>
        </div>
       
        
        <div v-else>
            <br>
        <p style="text-align:center;color: red;">{{message}}</p>
       <br>
       </div>
       

        <button v-if="current !== 'subjects'" @click="goBack" class="btn btn-primary">Go Back</button>

       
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
    font-weight: 300;
}
.user {
    
    background-color: #FBFBFB;
    padding: 20px;
}


.elements {
    text-align: center;
    margin: 20px auto;
    max-width: 800px;
    background: white;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.1);
}


.user h1 {
    color: black;
   font-weight: 500;
    margin-bottom: 20px;
}


.elements ul {
    list-style-type: none;
    padding: 0;
}

.elements li {
    background: #DCE8FF;
    margin: 10px 0;
    padding: 15px;
    border-radius: 8px;
    transition: transform 0.3s ease-in-out, background 0.3s ease-in-out;
}

.elements li:hover {
    transform: scale(1.03);
    background: #E6DFFF;
}


.elements h2 a {

    color:black;
    
    font-weight:600;
    font-size: 2rem;
}



.elements p {
    color: black;
    font-size: 1.5rem;
    margin-top: 5px;
}

.quiz{
   
    background-color: white;
    padding: 20px;
    border-radius:10px;
    
    width:auto



}
span{
    font-weight: 300;
    font-family: 'Inter', sans-serif;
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