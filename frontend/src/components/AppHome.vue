<template>
  <div class="container-fluid home d-flex flex-column justify-content-center align-items-center text-center">
    <h1 class="display-3 fw-bold mt-5">Welcome to Quiz Master</h1>
    <p class="lead fst-italic">Master the Quiz, Master the Game!</p>
    <div class="d-flex flex-column flex-md-row gap-3 mt-4">
    <router-link to="/login">
      <button class="btn btn-primary btn-lg px-5">Login</button>
    </router-link>
    <router-link to="/register">
      <button class="btn btn-outline-primary btn-lg px-5">Register</button>
    </router-link>
    </div>
  </div>
</template>



<style scoped>
.home {
  min-height: 100vh;
  position: relative;
  padding-bottom: 60px;
  background: linear-gradient(to bottom right, #e3f2fd, #ffffff);
  
}
button{
    font-size: 1.5rem;
    padding: 10px 20px;
    margin: 10px;

    transition: transform 0.3s ease-in-out;
}
button:hover {
    transform: scale(1.1);
}
</style>

