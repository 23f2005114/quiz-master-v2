<template>
    <div class="container-fluid login-page d-flex justify-content-center align-items-center vh-100">
        
        <div class="card shadow p-4" style="min-width: 350px; max-width: 400px; width: 100%;">
        <h2 class="text-center mb-4 fw-bold">Login</h2>
        <form @submit.prevent="submitLoginForm">
        <div class="mb-3">
            <label class="form-label">Username (Email ID)</label>
            <input class="form-control" type="text" v-model="username" >
        </div>
        <div class="mb-3">
            <label class="form-label">Password</label>
            <input class="form-control" type="password" v-model="password" >
        </div>
            <button class="btn btn-primary" :disabled="isLoading"><span v-if="isLoading" class="spinner-border spinner-border-sm me-2" role="status"></span>Login</button>
            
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
            message:null,
            isLoading:false,
        }
    },
    methods:{
        submitLoginForm(){
            this.isLoading=true;
            fetch('http://localhost:5000/flaskapi/login',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json'
                },
                body:JSON.stringify({
                    username:this.username,
                    password:this.password,
                })
            }).then(async (response)=>{
                this.isLoading=false;
                const data=await response.json();
                if(response.ok){
                   localStorage.setItem("token",data.token);
                   localStorage.setItem("role",data.role);
                   this.$root.dialogBox(data.message);
                   this.$router.push(data.role==="admin" ? "/admin" : "/user");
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
.login-page {
  background: linear-gradient(to right,  #e3f2fd, #d0f4f2);
    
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