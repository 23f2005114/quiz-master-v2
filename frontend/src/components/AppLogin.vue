<template>
    <div>
        
        
        <form @submit.prevent="submitLoginForm">
            <label>Username (Email ID)</label>
            <input type="text" v-model="username">
            <label>Password</label>
            <input type="password" v-model="password">
            <button>Login</button>
            <br>
            <div v-if="isLoading" class="spinner-border spinner-border-sm text-primary me-2" role="status"></div>
        </form>
        <p style="color: red;" v-if="message">{{ message }}</p>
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