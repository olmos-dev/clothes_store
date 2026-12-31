import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { 
  getTrademarks,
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

  // Pagination
  count: 0,
  next: null,
  previous: null,
  currentPage: 1,
  pageSize: 10,

  // Each operation maintains its own state so as not to block the others
  loading: false,
  error: null,
  deleteId: null,
  deleteLoading :false,
  deleteError: null


};

const trademarkSlice = createSlice({
  name: "trademarks",
  initialState,
  reducers: {},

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

export default trademarkSlice.reducer;
