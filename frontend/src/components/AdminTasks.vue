<template>
    <div>
    <AdminHeader/>
    <br>
        <h2 class="text-xl font-bold mb-4">Manual Task Triggers</h2>
        <p class="mb-6 text-gray-600">Hello Admin,</p>
        <p class="mb-6 text-gray-600">The below tasks are already scheduled periodically. You may trigger them manually during urgency</p>

      
        <div>
        <ul style="list-style: none;">
            <li><p>1. Send Quiz Reminders NOW: <button :disabled="isLoading" class="btn btn-primary" @click="sendReminder">
                <span v-if="isLoading1">
                   <div class="spinner-border spinner-border-sm text-light me-2" role="status"></div>
                    Sending...
                </span>
                <span v-else>
                    Click Here
                </span>
           </button>
           </p>
           </li>

            <li><p>2. Send Performance Reports NOW: <button  :disabled="isLoading" class="btn btn-primary" @click="sendReport">
                <span v-if="isLoading2">
                   <div class="spinner-border spinner-border-sm text-light me-2" role="status"></div>
                   Sending...
                </span>
               <span v-else>
                   Click Here
                </span>
            </button>
            </p>
            </li>
            
            <li><p>3. Export Admin CSV: <button  :disabled="isLoading" class="btn btn-primary" @click="sendCSV">
                <span v-if="isLoading3">
                   <div class="spinner-border spinner-border-sm text-light me-2" role="status"></div>
                   Exporting...
                </span>
               <span v-else>
                   Click Here
                </span>
            </button>
            </p>
            </li>
        </ul>
        </div>


    </div>
</template>

<script>
import AdminHeader from './AdminHeader.vue';

export default{
    components:{AdminHeader},
    data(){
        return{
      isLoading1:false,
      isLoading2:false,
      isLoading3:false,
        }
    },
    methods:{
        sendReminder(){
            this.isLoading1=true
            fetch('http://localhost:5000/flaskapi/run-daily',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
            }).then(async (response)=>{
                this.isLoading1=false;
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
            this.isLoading2=true
            fetch('http://localhost:5000/flaskapi/run-monthly',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
            }).then(async (response)=>{
                this.isLoading2=false;
                const data=await response.json();
                if(response.ok){
                  this.$root.dialogBox(data.message);
                }
            })
            .catch(error=>{
                console.log(error);
            })
        },
        sendCSV(){
            this.isLoading3=true
            fetch('http://localhost:5000/flaskapi/admin-csv',{
                method:'POST',
                headers:{
                    'Content-Type':'application/json',
                    Authorization: `Bearer ${localStorage.getItem("token")}`
                },
            }).then(async (response)=>{
                this.isLoading3=false;
                const data=await response.json();
                if(response.ok){
                  this.$root.dialogBox(data.message);
                }
            })
            .catch(error=>{
                console.log(error);
            })
        }

    }
}
</script>

<style scoped>
h2 {
  
  font-weight: 700;
  text-align: center;
  margin-top: 20px;
}

p {
 
  font-size: 1rem;
  color: #444;
}

ul {
  background-color: #f5fbff;
  border: 1px solid #cde0ec;
  border-radius: 12px;
  padding: 25px;
  margin: 20px auto;
  max-width: 700px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
}

ul li {
  margin-bottom: 25px;
}

button {
  margin-left: 10px;
  min-width: 140px;
   transition: transform 0.3s ease-in-out;
}
button:hover {
  transform: scale(1.05);
}

</style>