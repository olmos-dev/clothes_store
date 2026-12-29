import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { getCategories } from "./categoryService";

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

      // Pending
      .addCase(fetchCategories.pending, (state) => {
        state.loading = true;
        state.error = null;
      })

      // Fulfilled
      .addCase(fetchCategories.fulfilled, (state, action) => {
        state.loading = false;

        state.categories = action.payload.results;

        state.count = action.payload.count;
        state.next = action.payload.next;
        state.previous = action.payload.previous;

        state.currentPage = action.meta.arg.page;
        state.pageSize = action.meta.arg.pageSize;
      })

      // Rejected
      .addCase(fetchCategories.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload || "Error al consultar categorías.";
      });
  },
});

export const { clearCategoryError } = categorySlice.actions;

export default categorySlice.reducer;
