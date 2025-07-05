<template>
    <div>
    <h1>New Quiz</h1>

    <form @submit.prevent="addQuiz">
        <p v-if="isLoading">LOADING.....</p>
        <label>Chapter ID</label>
        <input type="number" v-model="chapterId">

        <label>Quiz Title</label>
        <input type="text" v-model="title">

        <label>Date Of Quiz</label>
        <input type="date" v-model="date">

        <label>Time Duration</label>
        <input type="time" v-model="time">

        <label>Remarks</label>
        <input type="text" v-model="remarks">

        <button>Add</button>
    </form>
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