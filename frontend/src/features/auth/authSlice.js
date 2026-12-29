import { createAsyncThunk, createSlice } from "@reduxjs/toolkit";
import { apiRequest } from "../../api/api";

export const loginUser = createAsyncThunk(
  "auth/loginUser",
  async (credentials, { rejectWithValue }) => {
    try {
      await apiRequest("/auth/csrf/");

      return await apiRequest("/auth/jwt/create/", {
        method: "POST",
        body: credentials,
      });

    } catch (error) {
      console.log(error.message)
      return rejectWithValue(error.message);
    }
  }
);

export const refreshAccess = createAsyncThunk("auth/refreshAccess", async (_, { rejectWithValue }) => {
  try {
    await apiRequest("/auth/csrf/");
    return await apiRequest("/auth/jwt/refresh/", { method: "POST" });
  } catch (error) {
    return rejectWithValue(error.message);
  }
});

export const getCurrentUser = createAsyncThunk("auth/getCurrentUser", async (access, { rejectWithValue }) => {
  try {
    //console.log(await apiRequest("/auth/users/me/", { access }))
    return await apiRequest("/auth/users/me/", { access });
  } catch (error) {
    return rejectWithValue(error.message);
  }
});

export const logoutUser = createAsyncThunk("auth/logoutUser", async (_, { rejectWithValue }) => {
  try {
    await apiRequest("/auth/csrf/");
    await apiRequest("/auth/jwt/logout/", { method: "POST" });
    return true;
  } catch (error) {
    return rejectWithValue(error.message);
  }
});

const authSlice = createSlice({
  name: "auth",
  initialState: { access: null, user: null, loading: false, error: null },
  reducers: {
    clearAuth: (state) => {
      state.access = null;
      state.user = null;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(loginUser.pending, (state) => { state.loading = true; state.error = null; })
      .addCase(loginUser.fulfilled, (state, action) => { state.loading = false; state.access = action.payload.access; })
      .addCase(loginUser.rejected, (state, action) => { state.loading = false; state.error = action.payload; })
      .addCase(refreshAccess.fulfilled, (state, action) => { state.access = action.payload.access; })
      .addCase(refreshAccess.rejected, (state) => { state.access = null; state.user = null; })
      .addCase(getCurrentUser.fulfilled, (state, action) => { state.user = action.payload; state.loading = false; })
      .addCase(getCurrentUser.rejected, (state) => { state.access = null; state.user = null; state.loading = false; })
      .addCase(logoutUser.fulfilled, (state) => { state.access = null; state.user = null; state.loading = false; })
      .addCase(logoutUser.rejected, (state, action) => { state.error = action.payload; state.loading = false; });
  },
});

export const { clearAuth } = authSlice.actions;
export default authSlice.reducer;
