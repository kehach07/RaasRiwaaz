// stores/authStore.ts
import { defineStore } from 'pinia'
import { jwtDecode } from 'jwt-decode'
import authService from '@/services/auth_service'
import router from '@/router'
export const useAuthStore = defineStore('auth', {
  state: () => ({
    isAuthenticated: false,
    user: '',
    token: null,
    decodedUser: null,
    error: false,
    usernotExisted: '',
    invalidLoginMessage: '',
    registerSuccessMessage: '',
    registerErrorMessage: '',
    roleforfindyourspot:'',
    user_name: '',
    errors: '',
    success: '',
    isLoading: false,
    getuserdetails: '',
    user_id: ''

  }),
  actions: {
    async login(username: string, password: string) {
  this.invalidLoginMessage = ''
  try {
    const res = await authService.login(username, password)
    console.log('in',res.data.admin.name)
    localStorage.setItem('name', res.data.admin.name)
    this.user = { username: res.data.admin.name }
    router.push('/display')
    console.log('push')
    
  } catch (e: any) {
    this.invalidLoginMessage = e?.response?.data?.error || 'Login failed'
  }
},



    // ✅ ADD THIS to load values from localStorage on page refresh
    initializeFromLocalStorage() {
      const token = localStorage.getItem('access_token')
      const role = localStorage.getItem('role')
      const username = localStorage.getItem('user_name')

      if (token && role) {
        this.token = token
        this.roleforfindyourspot = role
        console.log("this.roleforfindyourspot",this.roleforfindyourspot)
        this.isAuthenticated = true
        this.user = { username, role }
        this.decodedUser = jwtDecode(token)
      }
    },
    async register(userData: {
      name: string,
      surname: string,
      email:string,
      password_hash: string,
      location: string,
      total_budget: string
    }) {
      try {
        const res = await authService.register(userData)
        this.registerSuccessMessage = res.data.message || 'Registration successful'
        this.registerErrorMessage = ''
        router.push('/') // Redirect after registration
      } catch (e: any) {
        this.registerErrorMessage = e?.response?.data?.error || 'Registration failed'
        this.registerSuccessMessage = ''
      }
    },

    logout() {
      localStorage.removeItem('access_token')
      localStorage.removeItem('user_name')
      localStorage.removeItem('role')
      this.isAuthenticated = false
      this.user = null
      this.token = null
      this.decodedUser = null
      router.push('/login')
    },
    async updateParkingLotsAction(id:number,data: any) {
      this.success = ''
      this.errors = ''
      try {
        const res: any = await authService.updateuserprofile(id,data)
        this.success = 'Uodated User Profile Successfully!'
      } catch (errors: any) {
        this.isLoading = false
        this.error = errors.message
      }
    },
    async getUserDetails(id:number) {
      try {
        const res = await authService.getUserDetails(id)
        this.getuserdetails = res
      } catch (error) {
        console.log(error)
      }
    },
  }
})
