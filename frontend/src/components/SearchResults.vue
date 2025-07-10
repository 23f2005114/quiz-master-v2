<template>
    <div>
    
      <br>
<div class="search" v-if="found">
    <h2 style="text-align:center">Search Results for "{{ query }}"</h2>




    
      <div v-if="type==='subjects'">
          <ul>

                <li>Subject Name: {{ data.name }}</li>
            <li>Subject Description: {{ data.description }}</li>

        </ul>
      </div>

    
    <div v-else-if="type==='quizzes'"><ul>

                <li>Quiz Title: {{ data.title }}</li>
            <li>Date of Quiz: {{ data.date_of_quiz }}</li>

        </ul></div>
    
    <div v-else-if="type==='users'"><ul>

                <li>Username: {{ data.username }}</li>
            <li>Full Name: {{ data.full_name }}</li>
             <li>Qualification: {{ data.qualification }}</li>
              <li>Date Of Birth: {{ data.dob}}</li>

        </ul></div>
    
    <div v-else-if="type==='questions'">
        <ul>

        <li>Question Statement: {{ data.question_statement }}</li>
        <li>Option 1: {{ data.option1 }}</li>
        <li>Option 2: {{ data.option2 }}</li>
        <li>Option 3: {{ data.option3 }}</li>
        <li>Option 4: {{ data.option4 }}</li>
        <li>Correct Option: {{ data.correct_option }}</li>


        </ul>
    </div>


</div>


  <div v-if="role==='admin'">
    <router-link  :to="{name:'admin'}">
              <button class="btn btn-dark" type="submit">Back to Home</button>
   </router-link>
  </div>
   <div v-else>
    <router-link  :to="{name:'user'}">
              <button class="btn btn-dark" type="submit">Back to Home</button>
   </router-link>
   </div>
    
    

    </div>
    
</template>


<script>
export default{
    data(){
        return{
            type:this.$route.params.type,
            query:this.$route.params.query,
            role:localStorage.getItem("role"),
            data:null,
            found:false,
        }
    },
    created(){
         fetch(`http://localhost:5000/flaskapi/search?query=${this.query}&type=${this.type}`,{
                method:'GET',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
                
            }).then(async (response)=>{
                
                const data=await response.json();
                if(response.ok){
                   this.data=data;
                   this.found=true;
                }
                else{
                    
                    this.$root.dialogBox(data.message);
                }
            })
            .catch(error=>{
                console.log(error);
            })
    }
    
}

</script>

<style scoped>
ul{
    list-style: none;
}
.search{
 max-width: 900px;
 max-height:800px;
 margin: auto;
 background: #C5BAFF;
 padding: 20px;
border-radius: 8px;
box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.1);
font-size:20px;
}
button {
  
  padding: 10px;
  margin-top: 10px;
  font-size: 1rem;
  transition: transform 0.3s ease-in-out;
}

button:hover {
  transform: scale(1.05);
}

</style>