import { createRouter, createWebHistory } from 'vue-router'
import UserDashboard from '@/components/UserDashboard.vue'
import AdminDashboard from '@/components/AdminDashboard.vue'
import AppLogin from '@/components/AppLogin.vue'
import AppHome from '@/components/AppHome.vue'
import AppRegister from '@/components/AppRegister.vue'
import AddChapter from '@/components/AddChapter.vue'
import AddSubject from '@/components/AddSubject.vue'
import EditChapter from '@/components/EditChapter.vue'
import AddQuestion from '@/components/AddQuestion.vue'
import AddQuiz from '@/components/AddQuiz.vue'
import EditQuestion from '@/components/EditQuestion.vue'
import AdminQuiz from '@/components/AdminQuiz.vue'
import UsersList from '@/components/UsersList.vue'
import AdminSummary from '@/components/AdminSummary.vue'
import StartQuiz from '@/components/StartQuiz.vue'
import UserReview from '@/components/UserReview.vue'
import UserScores from '@/components/UserScores.vue'
import SearchResults from '@/components/SearchResults.vue'
import AdminTasks from '@/components/AdminTasks.vue'

const router = createRouter({
  history: createWebHistory(),
  routes:[
    {path:'/',name:'home',component:AppHome},

    {path:'/login',name:'login',component:AppLogin},
    {path:'/register',name:'register',component:AppRegister},
    {path:'/search/:type/:query',name:'admin-search',component:SearchResults},

    {path:'/admin',component:AdminDashboard,name:'admin',meta:{requiresAuth: true,role: 'admin'}},
    {path:'/admin/add-subject',name:'add-subject',component:AddSubject,meta:{requiresAuth: true,role: 'admin'}},
    {path:'/admin/add-chapter/:subjectId',name:'add-chapter',component:AddChapter,meta:{requiresAuth: true,role: 'admin'}},
    {path:'/admin/edit-chapter/:chapterId',name:'edit-chapter',component:EditChapter,meta:{requiresAuth: true,role: 'admin'}},
    
    {path:'/admin/users',component:UsersList,name:'admin-users',meta:{requiresAuth: true,role: 'admin'}},

   {path:'/admin/summary',component:AdminSummary,name:'admin-summary',meta:{requiresAuth: true,role: 'admin'}},

   {path:'/admin/tasks',component:AdminTasks,name:'admin-tasks',meta:{requiresAuth: true,role: 'admin'}},

    {path:'/admin/quiz',component:AdminQuiz,name:'admin-quiz',meta:{requiresAuth: true,role: 'admin'}},
    {path:'/admin/quiz/add-quiz',name:'add-quiz',component:AddQuiz,meta:{requiresAuth: true,role: 'admin'}},
    {path:'/admin/quiz/add-question/:quizId',name:'add-question',component:AddQuestion,meta:{requiresAuth: true,role: 'admin'}},
    {path:'/admin/quiz/edit-question/:questionId',name:'edit-question',component:EditQuestion,meta:{requiresAuth: true,role: 'admin'}},

    {path:'/user',component:UserDashboard,name:'user',meta:{requiresAuth: true, role: 'user'}},
    {path:'/user/attempt-quiz/:quizId',component:StartQuiz,name:'user-attempt-quiz',meta:{requiresAuth: true, role: 'user'}},
    {path:'/user/scores',component:UserScores,name:'user-scores',meta:{requiresAuth: true, role: 'user'}},
    {path:'/user/review/:quizId',component:UserReview,name:'user-review',meta:{requiresAuth: true, role: 'user'}},
    

  ]
})
router.beforeEach((to,from,next)=>{
  const token=localStorage.getItem('token');
  const role=localStorage.getItem('role');

  if(to.meta.requiresAuth){
    if(!token){
      next('/');
    } else if(to.meta.role && role !== to.meta.role){
      next('/');
    } else {
      next();
    }
  } else {
    next();
  }
});

export default router
