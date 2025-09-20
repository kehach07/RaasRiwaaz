// stores/authStore.ts
import { defineStore } from 'pinia'
import { jwtDecode } from 'jwt-decode'
import displayService from '@/services/display_service.js'
import router from '@/router'
export const useDisplayStore = defineStore('display', {
  state: () => ({
    user: null,
    isLoading: false,
    parkinglotlist: '',
    success:'',
    error:'',
    parkingDetail: '',
    updateparkingDetail: '',
    getbyparkinglotlist:'',
    getbyOccupiedparkingspotlist: '',
    getallparkinglist: '',
    imagelist: '',
    parkingRevenuelist: '',
    parkingUserUsagelist: ''
  }),
  actions: {
    
   async getAllParkinglotAction() {
      try {
        const res = await displayService.getparkinglot()
        console.log(res)
        this.parkinglotlist = res.data
      } catch (error) {
        console.log(error)
      }
    },
    async UploadImageCholi(data: any) {
      this.success = ''
      this.error = ''
      try {
        const res: any = await displayService.uploadImage(data)
        this.success = 'New Dress Added!'
        this.parkingDetail = res
      } catch (error: any) {
        this.isLoading = false
        this.error = error.message
      }
    },
     async updateParkingLotsAction(id:number,data: any) {
      this.success = ''
      this.error = ''
      try {
        const res: any = await displayService.updateparkingLots(id,data)
        this.success = 'Uodated Parking Lot Successfully!'
        this.updateparkingDetail = res
      } catch (error: any) {
        this.isLoading = false
        this.error = error.message
      }
    },
    async getByIdAllParkinglotAction(id:number) {
      try {
        const res = await displayService.getbyidparkinglot(id)
        this.getbyparkinglotlist = res.data
      } catch (error) {
        console.log(error)
      }
    },
    async getByIdOccupiedParkingSpotAction(id:number) {
      try {
        const res = await displayService.getbyidOccupiedparkingSpot(id)
        this.getbyOccupiedparkingspotlist = res.data
      } catch (error) {
        console.log(error)
      }
    },
    async DeleteByIdAllParkingSpotAction(id:number) {
      try {
        const res = await displayService.deletebyidparkingSpot(id)
        // this.getbyparkinglotlist = res.data
      } catch (error) {
        console.log(error)
      }
    },
    async getAllParkingLotSearchList(params: any) {
        try {
          const res: any = await displayService.searchParkingLots(params)
          this.getallparkinglist = res.data
          console.log("getallparkinglist",res)
        } catch (error) {
          console.log(error)
        }
      },
      async CalculateCostforReleasePark(data: any) {
      this.success = ''
      this.error = ''
      try {
        const res: any = await displayService.Calculatecost(data)
        this.success = 'Released Park Successfully!'
      } catch (error: any) {
        this.isLoading = false
        this.error = error.message
      }
    },
    async getAllDressImagesAction() {
      try {
        const res = await displayService.getimagedata()
        console.log(res)
        this.imagelist = res.data
      } catch (error) {
        console.log(error)
      }
    },
    async getAllParkingRevenueAction() {
      try {
        const res = await displayService.getparkingrevenue()
        console.log(res)
        this.parkingRevenuelist = res.data
      } catch (error) {
        console.log(error)
      }
    },
    async getAllParkingUserUsageAction() {
      try {
        const res = await displayService.getparkingUserUsage()
        console.log(res)
        this.parkingUserUsagelist = res.data
      } catch (error) {
        console.log(error)
      }
    },
    async DeleteByIdAllParkingLotAction(id:number) {
      try {
        const res = await displayService.deletebyidparkinglot(id)
        // this.getbyparkinglotlist = res.data
      } catch (error) {
        console.log(error)
      }
    },
  }
})
