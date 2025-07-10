<template>
    <div>
        <AdminHeader/>
        <div class="container">
          <br>
    <h1 style="text-align:center; font-weight: 600;">Users Currently Registered on Quiz Master</h1>
    <br>
    <table class="table table-striped table-bordered border-primary">

  <thead>

    <tr>
        <th scope="col">User ID</th>
      <th scope="col">Username</th>
      <th scope="col">Full Name</th>
      <th scope="col">Qualification</th>
      <th scope="col">Date of Birth</th>
      <th scope="col">Last Login</th>


    </tr>
  </thead>
  <tbody>


 
    <tr v-for="user in users" :key="user.username">

      <td >{{user.id-1}}</td>
      <td >{{user.username}}</td>
        <td >{{user.full_name}}</td>
        <td>{{user.qualification}}</td>
        <td >{{user.dob}}</td>
        <td >{{user.last_login}}</td>

    </tr>



  

  </tbody>
</table>
</div>
    </div>
</template>

<script>
import AdminHeader from './AdminHeader.vue'
export default{
    components:{AdminHeader},
    data(){
        return{
            users:[]
        }
    },
    methods:{
        getUsers(){
             fetch('http://localhost:5000/flaskapi/get-users',{
                method:'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
             }).then((response)=>{
                if(response.ok){
                    return response.json()
                }
             }).then((data)=>{
                this.users=data;
             }).catch(error=>{
                console.log(error)
             })
        }, 
    },
    mounted(){
       this.getUsers()
    }
}
</script>

<style scoped>
th{
  text-align: center;
}
</style>