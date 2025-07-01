import { createRouter, createWebHistory } from 'vue-router'
import UserDashboard from '@/components/UserDashboard.vue'
import AdminDashboard from '@/components/AdminDashboard.vue'
import AppLogin from '@/components/AppLogin.vue'
import AppHome from '@/components/AppHome.vue'
import AppRegister from '@/components/AppRegister.vue'

const router = createRouter({
  history: createWebHistory(),
  routes:[
    {path:'/',component:AppHome},
    {path:'/login',component:AppLogin},
    {path:'/register',component:AppRegister},
    {path:'/admin',component:AdminDashboard,name:'Admin',meta:{requiresAuth: true,role: 'admin'}},
    {path:'/user',component:UserDashboard,name:'User',meta:{requiresAuth: true, role: 'user'}},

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
