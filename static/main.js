let deleteUserId = null;

function openDeleteModal(id) {
    deleteUserId = id;
    document.getElementById("deleteModal").style.display = "flex";
}

function closeDeleteModal() {
    document.getElementById("deleteModal").style.display = "none";
}

document.getElementById("confirmDelete").addEventListener("click", function() {
    if (deleteUserId) {
        window.location.href = "/delete/" + deleteUserId;
    }
});
