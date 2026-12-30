import { apiRequest } from "../../api/api";


const CATEGORY_URL = "/api/categories/";

/**LIST CATEGORIES | GET */
export const getCategories = async ({ access, page = 1, pageSize = 10, search = '', ordering="-created_at" }) => {
  const params = new URLSearchParams({
    page: page,
    page_size: pageSize,
    ordering: ordering,
  });
  
  if (search.trim()) params.set('name', search.trim());
  
  return await apiRequest(
    `${CATEGORY_URL}?${params.toString()}`,
    {
      access,
    }
  );
};

/**ADD NEW CATEGORY | POST */
export async function createCategoryRequest(data, token) {
  return await apiRequest(`${CATEGORY_URL}`, {
    method: "POST",
    access: token,
    body: data,
  });
}

/** SHOW A CATEGORY | GET */
export async function getCategoryRequest(id, token) {
  return await apiRequest(`${CATEGORY_URL}${id}/`, {
    method: "GET",
    access: token,
  });
}

/**UPDATE A CATEGORY | PUT */
export async function updateCategoryRequest(id, data, token) {
  return await apiRequest(`${CATEGORY_URL}${id}/`, {
    method: "PUT",
    access: token,
    body:data,
  });
}

/**DELETE A CATEGORY | DELETE */
export async function destroyCategoryRequest(id, token){
  return await apiRequest(`${CATEGORY_URL}${id}/`, {
    method:"DELETE", 
    access:token,
  });
}
