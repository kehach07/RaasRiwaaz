import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/auth/loginpage.vue'
import register from '../views/auth/register.vue'
import display from '../views/Dashboard/Display.vue'
import clientdata from '../views/ClientData/clientdata.vue'
import expense from '../views/Expenses/expense.vue'
import summary from '../views/summary/summary.vue'
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'login',
      component: Login,
    },
     {
      path: '/register',
      name: 'register',
      component: register,
    },
    {
      path: '/display',
      name: 'display',
      component: display,
    },
    {
      path: '/clientdata',
      name: 'clientdata',
      component: clientdata,
    },
    {
      path: '/expense',
      name: 'expense',
      component: expense,
    },
    {
      path: '/summary',
      name: 'summary',
      component: summary,
    },
  ]
})

export default router
