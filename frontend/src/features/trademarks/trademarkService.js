import { apiRequest } from "../../api/api";


const TRADEMARK_URL = "/api/trademarks/";

/**LIST TRADEMARK | GET */
export const getTrademarks = async ({ access, page = 1, pageSize = 10, search = '', ordering="-created_at" }) => {
  const params = new URLSearchParams({
    page: page,
    page_size: pageSize,
    ordering: ordering,
  });
  
  if (search.trim()) params.set('name', search.trim());
  
  return await apiRequest(
    `${TRADEMARK_URL}?${params.toString()}`,
    {
      access,
    }
  );
};

/**ADD NEW TRADEMARK | POST */
export async function createTrademarkRequest(data, token) {
  return await apiRequest(`${TRADEMARK_URL}`, {
    method: "POST",
    access: token,
    body: data,
  });
}

/**SHOW TRADEMARK */
export async function showTrademarkRequest(id, token){
  return await apiRequest(`${TRADEMARK_URL}${id}/`, { 
    access:token,
  });
}

/**EDIT TRADEMARK */
export async function updateTrademarkRequest(id, data, token) {
  return await apiRequest(`${TRADEMARK_URL}${id}/`, {
    method: "PUT",
    access: token,
    body: data,
  });
}

/**DELETE TRADEMARK */
export async function destroyTrademarkRequest(id, token){
  return await apiRequest(`${TRADEMARK_URL}${id}/`, {
    method:"DELETE", 
    access:token,
  });
}

