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