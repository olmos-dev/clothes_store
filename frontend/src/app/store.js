import { configureStore } from "@reduxjs/toolkit";
import authReducer from "../features/auth/authSlice";
import categoryReducer from "../features/categories/categorySlice"
import trademarkReducer from "../features/trademarks/trademarkSlice"


export const store = configureStore({
  reducer: { 
    auth:authReducer, 
    categories:categoryReducer,
    trademarks:trademarkReducer,
  },
});
