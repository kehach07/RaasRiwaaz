// services/auth_service.js
import api from "../intercepters/index"; // should be configured to include base URL

const authService = {};

authService.login = (name, password) => {
  const data = {
    name,
    password
  };

  return api.post("/api/admin/login", data, {
    headers: {
      'Content-Type': 'application/json'
    }
  });
};
authService.register = (userData) => {
  return api.post("/api/admin/register", userData, {
    headers: { "Content-Type": "application/json" }
  });
};
authService.updateuserprofile = (id,data) => {
  let token = localStorage.getItem('access_token')
  return api.put(`/api/update-user/${id}`, data, {
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json'
    }
  })
}
authService.getUserDetails = (id) => {
  return api.get(`/api/user-details/${id}`, {
    headers: { 'Content-Type': 'application/json' }
  });
};
export default authService;
