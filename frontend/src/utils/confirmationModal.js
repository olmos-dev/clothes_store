import Swal from "sweetalert2";


export async function confirmDelete(itemName, moduleName) {
  const result = await Swal.fire({
    title: "¿Estás seguro?",
    text: `¿Deseas eliminar ${moduleName} "${itemName}"? esta acción no se puede revertir` ,
    icon: "warning",
    showCancelButton: true,
    confirmButtonText: "Sí, eliminar",
    cancelButtonText: "Cancelar",
    confirmButtonColor: "#DC2626",
    cancelButtonColor: "#64748B",
    reverseButtons: true,
    focusCancel: true,
  });
  
  return result.isConfirmed;
}