import { apiRequest } from "../../api/api";


const CATEGORY_URL = "/api/categories/";

export const getCategories = async ({ access, page = 1, pageSize = 10, search = '' }) => {
  const params = new URLSearchParams({
    page: page,
    page_size: pageSize,
  });
  if (search.trim()) params.set('name', search.trim());
  return await apiRequest(
    `${CATEGORY_URL}?${params.toString()}`,
    {
      access,
    }
  );
};
