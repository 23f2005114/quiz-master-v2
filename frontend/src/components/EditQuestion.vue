<template>
    <div>
    <h1>Edit Question</h1>

    <form @submit.prevent="editChapter">
        <p v-if="isLoading">LOADING.....</p>
         <label>Question Statment</label>
        <input type="text" v-model="question_statement">

        <label>Option 1</label>
        <input type="text" v-model="option1">

        <label>Option 2</label>
        <input type="text" v-model="option2">

        <label>Option 3</label>
        <input type="text" v-model="option3">
        
        <label>Option 4</label>
        <input type="text" v-model="option4">

        <label>Correct Option</label>
        <select class="form-select custom-input" v-model="correct_option" required>
         <option value="0">No Change</option>  
        <option value="1">Option 1</option>
        <option value="2">Option 2</option>
        <option value="3">Option 3</option>
        <option value="4">Option 4</option>
        </select>
        <button>Edit</button>
    </form>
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
        editChapter(){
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