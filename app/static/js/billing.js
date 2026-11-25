document.addEventListener('DOMContentLoaded', () => {
    const cartItems = document.getElementById('cartItems');
    const addButtons = document.querySelectorAll('.add-product');
    const form = document.getElementById('billingForm') || document.getElementById('purchaseForm');

    if (!cartItems || !form) return;

    const itemState = [];

    function updateCart() {
        cartItems.innerHTML = '';
        const existingHiddenInputs = form.querySelectorAll('input[name="items[]"]');
        existingHiddenInputs.forEach(input => input.remove());

        if (!itemState.length) {
            cartItems.innerHTML = '<tr><td colspan="5" class="text-center">Add products from the catalog below.</td></tr>';
            return;
        }

        let cartTotal = 0;

        itemState.forEach(item => {
            const itemTotal = item.price * item.quantity;
            cartTotal += itemTotal;

            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${item.name}</td>
                <td>₹ ${item.price.toFixed(2)}</td>
                <td>${item.quantity}</td>
                <td>₹ ${itemTotal.toFixed(2)}</td>
                <td>
                    <button type="button" class="btn btn-link text-danger remove-item" data-id="${item.id}">
                        <i class="bi bi-trash"></i>
                    </button>
                </td>
            `;
            cartItems.appendChild(row);

            const hiddenInput = document.createElement('input');
            hiddenInput.type = 'hidden';
            hiddenInput.name = 'items[]';
            hiddenInput.value = `${item.id}:${item.quantity}`;
            form.appendChild(hiddenInput);
        });

        const totalRow = document.createElement('tr');
        totalRow.classList.add('table-active');
        totalRow.innerHTML = `
            <td colspan="3" class="text-end fw-semibold">Cart Total</td>
            <td colspan="2" class="fw-semibold">₹ ${cartTotal.toFixed(2)}</td>
        `;
        cartItems.appendChild(totalRow);

        attachRemoveListeners();
    }

    function attachRemoveListeners() {
        const removeButtons = cartItems.querySelectorAll('.remove-item');
        removeButtons.forEach(button => {
            button.addEventListener('click', () => {
                const productId = button.dataset.id;
                const index = itemState.findIndex(item => item.id === productId);
                if (index !== -1) {
                    itemState.splice(index, 1);
                    updateCart();
                }
            });
        });
    }

    addButtons.forEach(button => {
        button.addEventListener('click', () => {
            const card = button.closest('.product-card');
            if (!card) return;
            const id = card.dataset.id;
            const price = parseFloat(card.dataset.price || '0');
            const name = card.querySelector('h6')?.textContent || 'Product';

            const existing = itemState.find(item => item.id === id);
            if (existing) {
                existing.quantity += 1;
            } else {
                itemState.push({ id, name, price, quantity: 1 });
            }
            updateCart();
        });
    });

    updateCart();
});
