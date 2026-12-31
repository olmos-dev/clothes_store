import * as yup from "yup";


export const trademarkSchema = yup.object({
  name: yup
    .string()
    .trim()
    .required("El nombre de la marca es obligatorio")
    .max(200, "Máximo 200 caracteres"),
});