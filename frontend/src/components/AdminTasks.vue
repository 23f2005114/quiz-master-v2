<template>
    <div>
    <AdminHeader/>
    <br>
        <h2 class="text-xl font-bold mb-4">Manual Task Triggers</h2>
        <p class="mb-6 text-gray-600">Hello Admin,</p>
        <p class="mb-6 text-gray-600">The below tasks are already scheduled periodically. You may trigger them manually during urgency</p>

        <p v-if="isLoading">LOADING>></p>
        <div class="flex gap-4">
            
            <button class="btn btn-primary" @click="sendReminder">Click to Send Quiz Reminders NOW</button>
            
         <br>
         <br>
        
            <button class="btn btn-primary" @click="sendReport">Click to Send Performance Reports NOW</button>
        </div>


    </div>
</template>

<script>
import AdminHeader from './AdminHeader.vue';

export default{
    components:{AdminHeader},
    data(){
        return{
      isLoading:false
        }
    },
    methods:{
        sendReminder(){
            fetch('http://localhost:5000/flaskapi/run-daily',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
            }).then(async (response)=>{
                this.isLoading=false;
                const data=await response.json();
                if(response.ok){
                  this.$root.dialogBox(data.message);
                }
            })
            .catch(error=>{
                console.log(error);
            })
        },

        sendReport(){
            fetch('http://localhost:5000/flaskapi/run-monthly',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
            }).then(async (response)=>{
                this.isLoading=false;
                const data=await response.json();
                if(response.ok){
                  this.$root.dialogBox(data.message);
                }
            })
            .catch(error=>{
                console.log(error);
            })
        },

    }
}
</script>