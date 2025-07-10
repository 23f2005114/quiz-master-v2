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
                <li class="nav-item"><router-link class="nav-link text-light fw-bold" :to="{name:'user'}">Home</router-link></li>
                <li class="nav-item"><router-link class="nav-link text-light fw-bold" :to="{name:'user-scores'}">Scores</router-link></li>
                <li class="nav-item"><router-link class="nav-link text-light fw-bold" :to="{name:'user-summary'}">Summary</router-link></li>
                <li class="nav-item"><button class="nav-link btn btn-danger text-light fw-bold"  @click="logOut">Logout</button></li>
            </ul>


            <h1 class="navbar-text text-light fw-bold ms-3" style="font-size: 20px;">Welcome, {{name}}</h1>


            <form class="d-flex ms-3" @submit.prevent="submitSearch">
                <input size="23" class="form-control me-2 bg-secondary text-light border-0" type="search" name="search-query"
                :placeholder="placeholder" aria-label="Search" v-model="query">
                <select class="form-select bg-dark text-light border-secondary me-2" name="type" v-model="type" required>
                <option value="" selected disabled hidden>Choose Type</option>
                <option value="subjects">Subjects</option>
                <option value="quizzes">Quizzes</option>
                </select>
                <button class="btn btn-success" >Search</button>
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
        name:'',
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
    },
    watch:{
        type(){
            if (this.type==='subjects'){
                this.placeholder="Enter Subject Name"
            }
            if (this.type==='quizzes'){
                this.placeholder="Enter Quiz Title"
            }

        }
    }
}
</script>

<style scoped>
select {
  color: #000000;
}

select::invalid {
  color: #999999;
}

.router-link-exact-active.nav-link {
  color: #00d1b2 !important;  
  font-weight: 700;
  border-bottom: 2px solid #00d1b2;
}
</style>