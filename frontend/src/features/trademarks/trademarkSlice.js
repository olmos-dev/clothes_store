import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { 
  getTrademarks,
  createTrademarkRequest,
  showTrademarkRequest,
  updateTrademarkRequest,
  destroyTrademarkRequest,
} from "./trademarkService";


//list all trademarks
export const fetchTrademarks = createAsyncThunk(
  "trademarks/fetchTrademarks",

  async ({ access, page = 1, pageSize = 10, search = '', ordering="-created_at" }, { rejectWithValue }) => {
    try {
      return await getTrademarks({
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

//add a trademark
export const createTrademark = createAsyncThunk(
  "trademarks/createTrademark",
  async (data, { getState, rejectWithValue }) => {
    try {
      const token = getState().auth.access;
      return await createTrademarkRequest(data, token);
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

//show a trademark
export const fetchTrademark = createAsyncThunk(
  "trademark/fetchTrademark",
  async (id, {getState, rejectWithValue}) => {
    try {
      const token = getState().auth.access;
      return await showTrademarkRequest(id, token);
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

//update trademark
export const updateTrademark = createAsyncThunk(
  "trademarks/updateTrademark",
  async ({id, data}, { getState, rejectWithValue }) => {
    try {
      const token = getState().auth.access;
      return await updateTrademarkRequest(id, data, token);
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

//delete trademark
export const destroyTrademark = createAsyncThunk(
  "trademarks/destroyTrademark",
  async (id, { getState, rejectWithValue }) => {
    try {
      const token = getState().auth.access;
      await destroyTrademarkRequest(id, token);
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
  trademarks: [],
  currentTrademark: null,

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

const trademarkSlice = createSlice({
  name: "trademarks",
  initialState,
  reducers: {
    clearTrademarkError: (state) => {
      state.error = null;
      state.createError = null;
      state.deleteError = null;
    },
    clearCurrentTrademark: (state) => {
      state.currentTrademark = null;
      state.detailError = null;
      state.updateError = null;
    },
  },

  extraReducers:(builder) => {
    builder
      /**LIST TRADEMARKS */
      .addCase(fetchTrademarks.pending, (state) => {
        state.loading = true;
        state.error = null;
      })

      .addCase(fetchTrademarks.fulfilled, (state, action) => {
        state.loading = false;

        state.trademarks = action.payload.results;

        state.count = action.payload.count;
        state.next = action.payload.next;
        state.previous = action.payload.previous;

        state.currentPage = action.meta.arg.page;
        state.pageSize = action.meta.arg.pageSize;
      })

      .addCase(fetchTrademarks.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload || "Error al consultar marcas.";
      })

      /**ADD CATEGORY */
      .addCase(createTrademark.pending, (state) => {
        state.createLoading = true;
        state.createError = null;
      })

      .addCase(createTrademark.fulfilled, (state) => {
        state.createLoading = false;
        state.createError = null;
      })

      .addCase(createTrademark.rejected, (state, action) => {
        state.createLoading = false;
        state.createError = action.payload;
      })

      /**SHOW CATEGORY */
      .addCase(fetchTrademark.pending, (state) => {
        state.detailLoading = true;
        state.detailError = null;
        state.currentTrademark = null;
      })

      .addCase(fetchTrademark.fulfilled, (state, action) => {
        state.detailLoading = false;
        state.currentTrademark = action.payload;
        state.detailError = null;
      })

      .addCase(fetchTrademark.rejected, (state, action) => {
        state.detailLoading = false;
        state.detailError = action.payload;
      })

      /**UPDATE CATEGORY */
      .addCase(updateTrademark.pending, (state) => {
        state.updateLoading = true;
        state.updateError = null;
      })

      .addCase(updateTrademark.fulfilled, (state, action) => {
        state.updateLoading = false;
        state.updateError = null;
        state.currentTrademark = action.payload;
        
        state.trademarks = state.trademarks.map((trademark) =>
          trademark.id === action.payload.id ? action.payload : trademark
        );
      })

      .addCase(updateTrademark.rejected, (state, action) => {
        state.updateLoading = false;
        state.updateError = action.payload;
      })

      /**DESTROY TRADEMARK*/
      .addCase(destroyTrademark.pending, (state, action) => {
        state.deleteId = action.meta.arg;
        state.deleteLoading = true;
        state.deleteError = null;
      })

      .addCase(destroyTrademark.fulfilled, (state, action) => {
        state.deleteLoading = false;
        state.deleteError = null;
        state.deleteId = null;

        const deletedId = String(action.payload);
        const hadTrademark = state.trademarks.some(
          (trademark) => String(trademark.id) === deletedId
        );

        state.trademarks = state.trademarks.filter(
          (trademark) => String(trademark.id) !== deletedId
        );
        
        if (hadTrademark) state.count = Math.max(0, state.count - 1);
      })

      .addCase(destroyTrademark.rejected, (state, action) => {
        state.deleteId = null
        state.deleteLoading = false;
        state.deleteError = action.payload;
      })

  }

});

export const { clearTrademarkError, clearCurrentTrademark } = trademarkSlice.actions;

export default trademarkSlice.reducer;
