<template>
    <div>
        
    <nav class="navbar navbar-expand-lg navbar-light bg-light">
  <div class="container-fluid">
    <router-link :to="{name:'home'}"><button class="btn btn-dark fw-bold" style="margin-right:5px ;">Quiz Master</button></router-link>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse justify-content-center" id="navbarSupportedContent">
      <ul class="navbar-nav me-auto mb-2 mb-lg-0">
        <li class="nav-item"><router-link class="nav-link fw-bold" :to="{name:'admin'}">Home</router-link></li>
        <li class="nav-item"><router-link class="nav-link fw-bold" :to="{name:'admin-quiz'}">Quiz</router-link></li>
       
        <li class="nav-item"><router-link class="nav-link fw-bold" :to="{name:'admin-tasks'}">Tasks</router-link></li>
        <li class="nav-item"><router-link class="nav-link fw-bold" :to="{name:'admin-users'}">Users</router-link></li>
        <li class="nav-item"><button class="nav-link btn btn-danger fw-bold" @click="logOut">Logout</button></li>
      </ul>

      <h1 class="navbar-text fw-bold ms-3" style="font-size: 24px; margin-left: 50px; margin-right:10px ">Welcome, Admin</h1>

      <form class="d-flex" @submit.prevent="submitSearch">
        <input size="23" class="form-control" type="search" name="search-query" :placeholder=" placeholder" aria-label="Search" v-model="query">
        <select class="form-select" name="type" v-model="type" required >
          <option value="" selected disabled hidden>Choose Type</option>
          <option value="users">Users</option>
          <option value="subjects">Subjects</option>
          <option value="quizzes">Quizzes</option>
          <option value="questions">Questions</option>
        </select>
        <button class="btn btn-outline-success">Search</button>
      </form>
    </div>
  </div>
</nav>
</div>
</template>

<script>
export default{
  data(){
    return{
    type:'',
    query:'',
    placeholder:'Search'

    }
  },
    methods:{
        logOut(){
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/");
        },
        submitSearch(){
          this.$router.push(`/search/${this.type}/${this.query}`)
        }
    },
    watch:{
        type(){
            if (this.type==='subjects'){
                this.placeholder="Enter Subject Name"
            }
            if (this.type==='quizzes'){
                this.placeholder="Enter Quiz Title"
            }
            if (this.type==='users'){
                this.placeholder="Enter Name"
            }
            if (this.type==='questions'){
                this.placeholder="Enter Question"
            }
        }
    }
}
</script>

<style>
select {
  color: #000000;
}

select::invalid {
  color: #999999;
}
.nav-item a
{
  text-decoration: none;
  color: inherit;
}
.form-control {
    border: 1px solid black;
    

}
.router-link-exact-active.nav-link {
  color: #9358c9 !important;  
  font-weight: 700;
  border-bottom: 2px solid #9358c9 ;
}

</style>