import * as yup from "yup";


export const categorySchema = yup.object({
  name: yup
    .string()
    .trim()
    .required("El nombre de la categoría es obligatorio")
    .max(200, "Máximo 200 caracteres"),
});