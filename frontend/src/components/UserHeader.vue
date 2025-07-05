<template>
    <div>
        
        <nav class="navbar navbar-expand-lg navbar-dark bg-dark border-bottom border-body" data-bs-theme="dark">
        <div class="container-fluid">

            <router-link :to="{name:'home'}"><button class="navbar-brand fw-bold text-dark btn btn-light" >Quiz Master</button></router-link>


            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent"
            aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
            </button>


            <div class="collapse navbar-collapse" id="navbarSupportedContent">
            <ul class="navbar-nav me-auto mb-2 mb-lg-0">
                <li class="nav-item"><router-link :to="{name:'user'}"><button class="nav-link text-light active">Home</button></router-link></li>
                <li class="nav-item"><router-link :to="{name:'user-scores'}"><a class="nav-link nav-link text-light">Scores</a></router-link></li>
                
                <li class="nav-item"><a class="nav-link text-danger text-light"  @click="logOut">Logout</a></li>
            </ul>


            <h1 class="navbar-text text-light fw-bold ms-3" style="font-size: 20px;">Welcome, {{name}}</h1>


            <form class="d-flex ms-3">
                <input class="form-control me-2 bg-secondary text-light border-0" type="search" name="search-query"
                placeholder="Search" aria-label="Search">
                <select class="form-select bg-dark text-light border-secondary me-2" name="type">
                <option value="subjects">Subjects</option>
                <option value="quizzes">Quizzes</option>
                </select>
                <button class="btn btn-success" type="submit">Search</button>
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
        name:''
        }
    },
    methods:{
        logOut(){
            localStorage.removeItem("token");
            localStorage.removeItem("role");
            this.$router.push("/");
        }
    },
    created(){
        fetch('http://localhost:5000/flaskapi/get-name',{
                method:'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
             }).then((response)=>{
                if(response.ok){
                    return response.json()
                }
             }).then((data)=>{
                this.name=data.name;
             }).catch(error=>{
                console.log(error)
             })
    }
}
</script>