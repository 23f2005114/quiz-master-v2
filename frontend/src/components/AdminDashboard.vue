<template>
    <div>
    <AdminHeader/>
     
     
     <router-link :to="{name:'add-subject'}"><button style="margin:20px" class="btn btn-dark"> Subject +</button></router-link>
     <div v-for="subject in subjects" :key="subject.name">
        <h1 class="text-uppercase" style="text-align:center ">{{subject.name}}</h1>
         <button @click="deleteSubject(subject.id)" class="custom-button btn btn-outline-danger" >Delete</button>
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
  <!-- {%for a in chapters[i.id]%} -->


    <tr v-for="chapter in subject.chapters " :key="chapter.name">
      <td>{{chapter.id}}</td>
      <td>{{chapter.name}}</td>
      <td>{{chapter.description}}</td>
        <td><div class="d-flex gap-2"><router-link :to="{name:'edit-chapter',params:{chapterId:chapter.id}}"><button style="margin-bottom:10px"  class="custom-button btn btn-outline-primary" >Edit</button></router-link> 
           <button @click="deleteChapter(chapter.id)" class="custom-button btn btn-outline-danger" >Delete</button></div></td>
    </tr>



  

  </tbody>
</table>
       
              <router-link :to="{name:'add-chapter',params:{subjectId:subject.id}}"><button class="custom-button btn btn-dark">Chapter +</button></router-link>
         
    </div>
     </div>
</template>

<script>
import AdminHeader from './AdminHeader.vue'

export default{
  components:{AdminHeader},
    data(){
      return{
        subjects:[]
      }
    },
    methods:{
        getSubjects(){
             fetch('http://localhost:5000/flaskapi/get-subjects-chapters',{
                method:'GET',
                headers: { Authorization: `Bearer ${localStorage.getItem("token")}` }
             }).then((response)=>{
                if(response.ok){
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