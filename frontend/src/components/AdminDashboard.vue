<template>
    <div>
    <AdminHeader/>
     
   
     
     
     <div  v-for="subject in subjects" :key="subject.name" class="contain position-relative">
        <h1 class="text-uppercase" style="text-align:center ">{{subject.name}}</h1>
         <i class="bi bi-trash-fill text-danger position-absolute top-0 end-0 m-3" role="button"
         @click="deleteSubject(subject.id)" title="Delete Subject"></i>
    <table class="table table-light">

  <thead>

    <tr>
      <th scope="col">ID</th>
      <th scope="col">Chapter Name</th>
      <th scope="col">Description</th>
      <th scope="col">Action</th>

    </tr>
  </thead>
  <tbody>
  
    <tr v-for="chapter in subject.chapters " :key="chapter.name">
      <td>{{chapter.id}}</td>
      <td>{{chapter.name}}</td>
      <td>{{chapter.description}}</td>
        <td><div class="d-flex gap-2" style="flex-wrap: nowrap;"><router-link :to="{name:'edit-chapter',params:{chapterId:chapter.id}}"><button style="margin-bottom:10px; white-space: nowrap; padding: 6px 12px;"  class=" btn btn-outline-primary fw-bold" >Edit</button></router-link> 
           <button @click="deleteChapter(chapter.id)" style="margin-bottom:10px; white-space: nowrap; padding: 6px 12px;"  class="btn btn-outline-danger fw-bold" >Delete</button></div></td>
    </tr>



  

  </tbody>
</table>
       
              <router-link :to="{name:'add-chapter',params:{subjectId:subject.id}}"><button class=" btn btn-dark fw-bold">Chapter +</button></router-link>
         
    </div>
    <router-link :to="{name:'add-subject'}" class="add-subject-btn"><button style="margin:20px" class="btn btn-dark fw-bold"> Subject +</button></router-link>
     </div>
      <AppFooter/>
</template>

<script>
import AdminHeader from './AdminHeader.vue'
import AppFooter from './AppFooter.vue';

export default{
  components:{AdminHeader,AppFooter},
    data(){
      return{
        subjects:[],
        isLoading:false
      }
    },
    methods:{
        getSubjects(){
          this.isLoading=true;
             fetch('http://localhost:5000/flaskapi/get-subjects-chapters',{
                method:'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
             }).then((response)=>{
                if(response.ok){
                  this.isLoading=false
                    return response.json()
                }
             }).then((data)=>{
                this.subjects=data;
             }).catch(error=>{
                console.log(error)
             })
        },
        
        deleteChapter(chapter_id){
          fetch(`http://localhost:5000/flaskapi/delete-chapter/${chapter_id}`,{
            method:'DELETE',
            headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }

          }).then(async (response)=>{
            const data=await response.json()
            if(response.ok){
                 this.$root.dialogBox(data.message);
            }
          }).catch(error=>{
            console.log(error)
          })
          this.getSubjects()
        },
        deleteSubject(subject_id){
            fetch(`http://localhost:5000/flaskapi/delete-subject/${subject_id}`,{
            method:'DELETE',
            headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }

          }).then(async (response)=>{
            const data=await response.json()
            if(response.ok){
                this.$root.dialogBox(data.message);
            }
          }).catch(error=>{
            console.log(error)
          })
          this.getSubjects()
        },
        
        
    },
    mounted(){
       this.getSubjects()
    }
}

</script>

<style scoped>

.contain {
    background-color: #f4f0fa; 
    border-radius: 30px;
    border: 2px solid black;
    padding: 20px;
    margin: 10px ;
    max-width: 100%;
    box-shadow: 3px 3px 10px rgba(0, 0, 0, 0.1);
    display: inline-flex;
    flex-direction: column;
    justify-content:center;
    align-items: center;
    
    


}
 h1{
   text-align:center;
   font-weight:bold;
   font-size:32px

}
 .table {
    width: 100%;
     overflow-x: auto;
    border: 1px solid black;
    border-collapse: collapse;


}


.table tbody tr:hover {
  background-color: #f9f9f9;
}

 .table th, .table td {
  padding: 15px;
  border: 1px solid #ccc;
  text-align: left;
  white-space: normal;       
  word-break: break-word;     
  vertical-align: top;
}
.bi-trash-fill:hover {
  transform: scale(1.1);
  transition: transform 0.2s ease-in-out;
}
.add-subject-btn {
  position: fixed;
  bottom: 20px;
  left: 20px;
  z-index: 1000;
}
button {
    width: auto;
   
    padding: 8px;
    font-size: 1rem;
    transition: transform 0.3s ease-in-out;

}

button:hover {
   transform: scale(1.1);
}
.contain:hover {
  transform: scale(1.02);
  transition: transform 0.2s ease-in-out;
}
.table th{
  text-align: center;
}
</style>