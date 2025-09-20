
import api from "../intercepters/index"; 
const displayService = {};

displayService.getparkinglot = () => {
  return api.get("/api/parkinglot", {
    headers: { 'Content-Type': 'application/json' }
  });
};

displayService.uploadImage = (data) => {
//   let token = localStorage.getItem('access_token')
  console.log("token",token)
  return api.post('/api/dresses/add', data, {
    headers: {
      Authorization: `Bearer ${token}`,
     "Content-Type": "multipart/form-data" 
    }
  })
}

displayService.updateparkingLots = (id,data) => {
  let token = localStorage.getItem('access_token')
  console.log("token",token)
  return api.put(`/api/parking-lot/${id}`, data, {
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json'
    }
  })
}
displayService.getbyidparkinglot = (id) => {
  return api.get(`/api/dresses/${id}`, {
    headers: { 'Content-Type': 'application/json' }
  });
};
// displayService.deletebyidparkingSpot = (id) => {
//   return api.delete(`/api/parking-spot/${id}`, {
//     headers: { 'Content-Type': 'application/json' }
//   });
// };
// displayService.getbyidOccupiedparkingSpot = (id) => {
//   return api.get(`/api/occupied-parking-spot/${id}`, {
//     headers: { 'Content-Type': 'application/json' }
//   });
// };

displayService.getimagedata = () => {
  return api.get("/api/dresses", {
    // headers: { 'Content-Type': 'application/json' }
  });
};

export default displayService;
