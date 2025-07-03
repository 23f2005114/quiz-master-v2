<template>
    <div>
        <h1 font-weight="700">QUIZ MASTER</h1>
    <nav class="navbar navbar-expand-lg navbar-light bg-light">
  <div class="container-fluid">
    <router-link :to="{name:'home'}"><button class="btn btn-dark" >Quiz Master</button></router-link>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse justify-content-center" id="navbarSupportedContent">
      <ul class="navbar-nav me-auto mb-2 mb-lg-0">
        <li class="nav-item"><router-link :to="{name:'admin'}"><button class="nav-link active">Home</button></router-link></li>
        <li class="nav-item"><router-link :to="{name:'admin-quiz'}"><a class="nav-link">Quiz</a></router-link></li>
        <li class="nav-item"><router-link :to="{name:'admin-summary'}"><a class="nav-link">Summary</a></router-link></li>
        <li class="nav-item"><router-link :to="{name:'admin-users'}"><a class="nav-link">Users</a></router-link></li>
        <li class="nav-item"><a class="nav-link text-danger" @click="logOut">Logout</a></li>
      </ul>

      <h1 class="navbar-text fw-bold ms-3" style="font-size: 24px; margin-left: 50px; margin-right:10px ">Welcome, Admin</h1>

      <form class="d-flex" >
        <input class="form-control me-2" type="search" name="search-query" placeholder="Search" aria-label="Search">
        <select class="form-select me-2" name="type">
          <option value="users">Users</option>
          <option value="subjects">Subjects</option>
          <option value="quizzes">Quizzes</option>
          <option value="questions">Questions</option>
        </select>
        <button class="btn btn-outline-success" type="submit">Search</button>
      </form>
    </div>
  </div>
</nav>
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