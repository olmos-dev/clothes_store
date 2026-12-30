import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { 
  getTrademarks,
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

  }

});

export default trademarkSlice.reducer;
