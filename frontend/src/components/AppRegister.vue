<template>
    <div>
      
        
        <form @submit.prevent="submitRegisterForm">
            <label>Username (Email ID)</label>
            <input type="text" v-model="username">

            <label>Password</label>
            <input type="password" v-model="password">
            
            <label>Full Name</label>
            <input type="text" v-model="fullName">

            <label>Qualification</label>
            <input type="text" v-model="qualification">

            <label>Date of Birth</label>
            <input type="date" v-model="dob">
           
            <button>Register</button>
            <br>
            <div v-if="isLoading" class="spinner-border spinner-border-sm text-light me-2" role="status"></div>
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
                    alert(data.message);
                }
            })
            .catch(error=>{
                console.log(error);
            })
        }
    }
}

</script>