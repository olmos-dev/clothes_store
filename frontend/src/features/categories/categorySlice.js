import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { getCategories, createCategoryRequest } from "./categoryService";

// Fetch categories
export const fetchCategories = createAsyncThunk(
  "categories/fetchCategories",

  async ({ access, page = 1, pageSize = 10, search = '' }, { rejectWithValue }) => {
    try {
      return await getCategories({
        access,
        page,
        pageSize,
        search,
      });

    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

//add category
export const createCategory = createAsyncThunk(
  "categories/createCategory",
  async (data, { getState, rejectWithValue }) => {
    try {
      const token = getState().auth.access;
      return await createCategoryRequest(data, token);
    } catch (error) {
      return rejectWithValue({
        message: error.message,
        status: error.status,
        statusText: error.statusText,
        data: error.data,
        fields: error.fields,
      });
    }
  }
);

const initialState = {
  categories: [],

  // Pagination
  count: 0,
  next: null,
  previous: null,
  currentPage: 1,
  pageSize: 10,

  // Request status
  loading: false,
  error: null,
};

const categorySlice = createSlice({
  name: "categories",
  initialState,

  reducers: {
    clearCategoryError: (state) => {
      state.error = null;
    },
  },

  extraReducers: (builder) => {
    builder
      
      /**LIST CATEGIRES */
      .addCase(fetchCategories.pending, (state) => {
        state.loading = true;
        state.error = null;
      })

      .addCase(fetchCategories.fulfilled, (state, action) => {
        state.loading = false;

        state.categories = action.payload.results;

        state.count = action.payload.count;
        state.next = action.payload.next;
        state.previous = action.payload.previous;

        state.currentPage = action.meta.arg.page;
        state.pageSize = action.meta.arg.pageSize;
      })

      .addCase(fetchCategories.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload || "Error al consultar categorías.";
      })

      /**ADD CATEGORY */
      .addCase(createCategory.pending, (state) => {
        state.loading = true;
        state.error = null;
      })

      .addCase(createCategory.fulfilled, (state) => {
        state.loading = false;
        state.error = null;
      })

      .addCase(createCategory.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })





  },
});

export const { clearCategoryError } = categorySlice.actions;

export default categorySlice.reducer;
