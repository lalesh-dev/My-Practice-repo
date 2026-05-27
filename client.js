const clientcompanynameInput = document.querySelector(
    'input[placeholder="Enter Your Business Name"]'
);
const clientPhoneInput = document.querySelector(
    'input[placeholder="Enter Phone Number"]'
);
const clientEmailInput = document.querySelector(
    'input[placeholder="Enter Your Email"]'
);
const clientAddlInput = document.querySelector(
    'input[placeholder="Enter Your Business Add"]'
);
// const checkbox = document.querySelector('checkbox');

const registrationtButton = document.querySelector('button');

registrationtButton.addEventListener('click', async(event) => {

    event.preventDefault();

    const clientName = clientcompanynameInput.value;
    const clientPhone = clientPhoneInput.value;
    const clientEmail = clientEmailInput.value;
    const clientAdd = clientAddlInput.value;

    if (clientName && clientPhone && clientEmail && clientAdd) {

        try {

            const response = await fetch('http://127.0.0.1:5000/clients', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    client_company_name: clientName,
                    client_phone: clientPhone,
                    client_email_id: clientEmail,
                    client_address: clientAdd
                })
            });

            const data = await response.json();

            if (response.ok) {

                alert('Data submitted successfully!');
                console.log(data);

                clientcompanynameInput.value = '';
                clientPhoneInput.value = '';
                clientEmailInput.value = '';
                clientAddlInput.value = '';

                getAllClient();

            } else {

                alert("Error submitting data.");
                console.log(data);

            }

        } catch (error) {

            console.error(error);
            alert('Error submitting data.');

        }

    } else {

        alert('Please fill all fields');

    }
});

const deleteButton = document.getElementById('deletebutton');

deleteButton.addEventListener('click', async(e) => {

    e.preventDefault();

    const clientId = document.getElementById('client_id').value;

    if (clientId === '') {

        alert('Please enter client ID');
        return;

    }

    try {

        const res = await fetch(`http://127.0.0.1:5000/clients/${clientId}`, {
            method: 'DELETE'
        });

        const data = await res.json();

        if (res.ok) {

            alert("Client deleted successfully");
            console.log(data);

            getAllClient();

        } else {

            alert("Delete failed");
            console.log(data);

        }

    } catch (error) {

        console.log("Error:", error);

    }

});

async function getAllClient() {

    try {

        const response = await fetch('http://127.0.0.1:5000/clients');
        const data = await response.json();

        console.log(data);

        const tbodyEle = document.getElementById('state-table-body');

        tbodyEle.innerHTML = '';

        for (let i = 0; i < data.length; i++) {

            const state = data[i];

            const trele = document.createElement('tr');

            tbodyEle.appendChild(trele);

            const tdelem1 = document.createElement('td');
            const tdelem2 = document.createElement('td');
            const tdelem3 = document.createElement('td');
            const tdelem4 = document.createElement('td');
            const tdelem5 = document.createElement('td');
            const tdelem6 = document.createElement('td');

            trele.appendChild(tdelem1);
            trele.appendChild(tdelem2);
            trele.appendChild(tdelem3);
            trele.appendChild(tdelem4);
            trele.appendChild(tdelem5);
            trele.appendChild(tdelem6);

            tdelem1.textContent = state.client_id;
            tdelem2.textContent = state.client_company_name;
            tdelem3.textContent = state.client_phone;
            tdelem4.textContent = state.client_email_id;
            tdelem5.textContent = state.client_address;
            tdelem6.textContent = state.client_is_active;

        }

    } catch (error) {

        console.error('Error fetching clients:', error);

    }

}

getAllClient();