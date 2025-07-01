<template>
    <div>
    <h1>
        User Dashboard
       
    </h1>
    <button @click="logOut" >LogOut</button>
    </div>
</template>

<script>
export default{
    methods:{
        logOut(){
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/");
        }
    }
}

</script>