<template>
    <div>
        <AdminHeader/>
        <div class="container">
    <h1 style="text-align:center">Users Currently Registered on Quiz Master</h1>
    <br>
    <table class="table table-striped table-bordered border-primary">

  <thead>

    <tr>
        <th scope="col">User ID</th>
      <th scope="col">Username</th>
      <th scope="col">Full Name</th>
      <th scope="col">Qualification</th>
      <th scope="col">Date of Birth (YYY-MM-DD)</th>


    </tr>
  </thead>
  <tbody>


 
    <tr v-for="user in users" :key="user.username">

      <td >{{user.id-1}}</td>
      <td >{{user.username}}</td>
        <td >{{user.full_name}}</td>
        <td>{{user.qualification}}</td>
        <td >{{user.dob}}</td>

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