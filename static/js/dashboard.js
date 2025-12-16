const form = document.getElementById("care-action");
const successMessage = document.getElementById("action-success");

if (form) {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const formData = new FormData(form);
    const payload = Object.fromEntries(formData.entries());
    try {
      const response = await fetch("/api/dashboard/actions", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (response.ok) {
        successMessage?.classList.remove("d-none");
        form.reset();
        setTimeout(() => successMessage?.classList.add("d-none"), 4000);
      }
    } catch (error) {
      console.error("Error al registrar acción", error);
    }
  });
}

