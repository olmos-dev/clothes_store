import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { getCategories, createCategoryRequest, getCategoryRequest, updateCategoryRequest, destroyCategoryRequest } from "./categoryService";

//fetch all categories
export const fetchCategories = createAsyncThunk(
  "categories/fetchCategories",

  async ({ access, page = 1, pageSize = 10, search = '', ordering="-created_at" }, { rejectWithValue }) => {
    try {
      return await getCategories({
        access,
        page,
        pageSize,
        search,
        ordering,
      });

    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

//add a category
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

//get a category
export const fetchCategory = createAsyncThunk(
  "categories/fetchCategory",
  async (id, {getState, rejectWithValue}) => {
    try {
      const token = getState().auth.access;
      return await getCategoryRequest(id, token);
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
)

//update a category
export const updateCategory = createAsyncThunk(
  "categories/updateCategory",
  async ({id, data}, { getState, rejectWithValue }) => {
    try {
      const token = getState().auth.access;
      return await updateCategoryRequest(id, data, token);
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

//delete a category
export const destroyCategory = createAsyncThunk(
  "categories/destroyCategory",
  async (id, { getState, rejectWithValue }) => {
    try {
      const token = getState().auth.access;
      await destroyCategoryRequest(id, token);
      return id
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
)

const initialState = {
  categories: [],
  currentCategory: null,

  // Pagination
  count: 0,
  next: null,
  previous: null,
  currentPage: 1,
  pageSize: 10,

  // Each operation maintains its own state so as not to block the others
  loading: false,
  error: null,
  createLoading: false,
  createError: null,
  detailLoading: false,
  detailError: null,
  updateLoading: false,
  updateError: null,
  deleteId: null,
  deleteLoading :false,
  deleteError: null
};

const categorySlice = createSlice({
  name: "categories",
  initialState,

  reducers: {
    clearCategoryError: (state) => {
      state.error = null;
      state.createError = null;
      state.detailError = null;
      state.updateError = null;
    },
    clearCurrentCategory: (state) => {
      state.currentCategory = null;
      state.detailError = null;
      state.updateError = null;
    },
  },

  extraReducers: (builder) => {
    builder
      
      /**LIST CATEGORIES */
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
        state.createLoading = true;
        state.createError = null;
      })

      .addCase(createCategory.fulfilled, (state, action) => {
        state.createLoading = false;
        state.createError = null;
      })

      .addCase(createCategory.rejected, (state, action) => {
        state.createLoading = false;
        state.createError = action.payload;
      })

      /**SHOW CATEGORY */
      .addCase(fetchCategory.pending, (state) => {
        state.detailLoading = true;
        state.detailError = null;
        state.currentCategory = null;
      })

      .addCase(fetchCategory.fulfilled, (state, action) => {
        state.detailLoading = false;
        state.currentCategory = action.payload;
        state.detailError = null;
      })

      .addCase(fetchCategory.rejected, (state, action) => {
        state.detailLoading = false;
        state.detailError = action.payload;
      })

      /**UPDATE CATEGORY */
      .addCase(updateCategory.pending, (state) => {
        state.updateLoading = true;
        state.updateError = null;
      })

      .addCase(updateCategory.fulfilled, (state, action) => {
        state.updateLoading = false;
        state.updateError = null;
        state.currentCategory = action.payload;
        
        state.categories = state.categories.map((category) =>
          category.id === action.payload.id ? action.payload : category
        );
      })

      .addCase(updateCategory.rejected, (state, action) => {
        state.updateLoading = false;
        state.updateError = action.payload;
      })

      /**DESTROY CATEGORY */
      .addCase(destroyCategory.pending, (state, action) => {
        state.deleteId = action.meta.arg;
        state.deleteLoading = true;
        state.deleteError = null;
      })

      .addCase(destroyCategory.fulfilled, (state, action) => {
        state.deleteLoading = false;
        state.deleteError = null;
        state.deleteId = null;

        const deletedId = String(action.payload);
        const hadCategory = state.categories.some(
          (category) => String(category.id) === deletedId
        );

        state.categories = state.categories.filter(
          (category) => String(category.id) !== deletedId
        );
        
        if (hadCategory) state.count = Math.max(0, state.count - 1);
      })

      .addCase(destroyCategory.rejected, (state, action) => {
        state.deleteId = null
        state.deleteLoading = false;
        state.deleteError = action.payload;
      })

  },
});

export const { clearCategoryError, clearCurrentCategory } = categorySlice.actions;

export const selectCategories = (state) => state.categories.categories;
export const selectCurrentCategory = (state) => state.categories.currentCategory;
export const selectCategoryById = (id) => (state) => state.categories.categories.find((category) => String(category.id) === String(id)) ?? null;
export const selectCategoryListLoading = (state) => state.categories.loading;
export const selectCategoryListError = (state) => state.categories.error;
export const selectCategoryCreateLoading = (state) => state.categories.createLoading;
export const selectCategoryCreateError = (state) => state.categories.createError;
export const selectCategoryDetailLoading = (state) => state.categories.detailLoading;
export const selectCategoryDetailError = (state) => state.categories.detailError;
export const selectCategoryUpdateLoading = (state) => state.categories.updateLoading;
export const selectCategoryUpdateError = (state) => state.categories.updateError;

export default categorySlice.reducer;
