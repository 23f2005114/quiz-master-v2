<template>
      <UserHeader/>
    <div>
      <br>
<div v-if="data">

 <p v-if="data.quiz_attempted==='NO'" style="text-align:center;color: red;">No quizzes attempted!! Cannot show summary charts</p>

<br>
<div v-if="data.quiz_attempted==='YES'">
    <h2 style="text-align:center">Summary Charts</h2>
<div style="display:flex">
    <div style="margin:50px" >
        <h3>Subject-wise Quiz Attempts</h3>
    <img :src="'data:image/png;base64,' + data.bar_chart" alt="Bar Chart">
</div>
    <div style="margin:50px">
        <h3>Month-wise Quiz Attempts</h3>
    <img :src="'data:image/png;base64,' + data.pie_chart" alt="Pie Chart">
    </div>

</div>
</div>
</div>
    </div>
</template>

<script>
import UserHeader from './UserHeader.vue';

export default{
    components:{UserHeader},
    data(){
       return{
        data:null
       }
    },
    created(){
        fetch('http://localhost:5000/flaskapi/user-summary',{
                method:'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
             }).then((response)=>{
                if(response.ok){
                    return response.json()
                }
             }).then((data)=>{
                this.data=data;
             }).catch(error=>{
                console.log(error)
             })
    }
}

</script>