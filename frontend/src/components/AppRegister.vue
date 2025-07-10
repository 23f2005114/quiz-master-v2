<template>
    <div class="container-fluid register-page d-flex justify-content-center align-items-center vh-100">
      
    <div class="card shadow p-4" style="min-width: 350px; max-width: 500px; width: 100%;">
      <h2 class="text-center mb-4 fw-bold">Register</h2>
        <form @submit.prevent="submitRegisterForm">
        <div class="mb-3">
             <label class="form-label">Username (Email ID)</label>
            <input type="email" v-model="username" class="form-control" >

        </div>
        <div class="mb-3">
            <label class="form-label">Password</label>
            <input type="password" v-model="password" class="form-control" >
        </div>
            
         <div class="mb-3">
            <label class="form-label">Full Name</label>
            <input type="text" v-model="fullName" class="form-control">
         </div>   
           
        <div class="mb-3">
           <label class="form-label">Qualification</label>
            <input type="text" v-model="qualification" class="form-control"> 
        </div>
           
        <div class="mb-3">
         <label class="form-label">Date of Birth</label>
            <input type="date" v-model="dob" class="form-control">
        </div>
            
           
            <button class="btn btn-success w-100" :disabled="isLoading"><span v-if="isLoading" class="spinner-border spinner-border-sm me-2" role="status"></span>Register</button>
        
        </form>
         <div v-if="message" class="alert alert-danger mt-3 text-center" role="alert">
        {{ message }}
      </div>
    </div>
</div>

</template>


<script>




export default{
  
    data(){
        return{
            username:'',
            password:'',
            fullName:'',
            qualification:'',
            dob:null,
            message:null,
            isLoading:false,
        }
    },
    methods:{
        submitRegisterForm(){
            this.isLoading=true;
            fetch('http://localhost:5000/flaskapi/register',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json'
                },
                body:JSON.stringify({
                    username:this.username,
                    password:this.password,
                    fullName:this.fullName,
                    qualification:this.qualification,
                    dob:this.dob,
                })
            }).then(async (response)=>{
                this.isLoading=false;
                const data=await response.json();
                if(response.ok){
                   this.$root.dialogBox(data.message);
                   this.$router.push('/login');
                }
                else{
                    this.message=data.message;
                   
                }
            })
            .catch(error=>{
                console.log(error);
            })
        }
    }
}

</script>

<style scoped>
.register-page {
 background: linear-gradient(to right, #d0f4f2, #f5d4f0 );
   

    padding: 30px;
    border-radius: 10px;
    box-shadow: 0px 20px 20px rgba(0, 0, 0, 0.2);
    
    text-align: center;
 
}

.card {
  border-radius: 12px;
  
}
button {
    width: 100%;
    
    padding: 8px;
    font-size: 1rem;
    transition: transform 0.3s ease-in-out;

}

button:hover {
   transform: scale(1.1);
}
input {
    border: 1px solid black;
    border-radius: 5px;
    padding: 8px;
    font-size: 1rem;
    
}



</style>
