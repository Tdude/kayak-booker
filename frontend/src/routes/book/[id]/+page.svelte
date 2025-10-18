<script lang="ts">
        import { onMount } from 'svelte';
        import { page } from '$app/stores';
        import { api } from '$lib/api';
        import { goto } from '$app/navigation';

        let kayak: any = null;
        let loading = true;
        let error = '';
        let success = false;

        let customerName = '';
        let customerEmail = '';
        let customerPhone = '';
        let rentalType = '2-3h';
        let startDate = '';
        let startTime = '09:00';
        let endDate = '';
        let customDays = 1;

        $: kayakId = parseInt($page.params.id);

        onMount(async () => {
                try {
                        kayak = await api.getKayak(kayakId);
                        const tomorrow = new Date();
                        tomorrow.setDate(tomorrow.getDate() + 1);
                        startDate = tomorrow.toISOString().split('T')[0];
                        updateEndDate();
                } catch (e: any) {
                        error = e.message;
                } finally {
                        loading = false;
                }
        });

        function updateEndDate() {
                if (!startDate) return;
                
                const start = new Date(`${startDate}T${startTime}`);
                let end = new Date(`${startDate}T${startTime}`);
                
                if (rentalType === '2-3h') {
                        end.setHours(start.getHours() + 3);
                } else if (rentalType === '1day') {
                        end.setDate(start.getDate() + 1);
                } else if (rentalType === 'weekend') {
                        end.setDate(start.getDate() + 2);
                } else {
                        end.setDate(start.getDate() + customDays);
                }
                
                endDate = end.toISOString().split('T')[0];
        }

        $: if (rentalType) updateEndDate();
        $: if (startDate) updateEndDate();
        $: if (startTime && rentalType === '2-3h') updateEndDate();
        $: if (customDays && rentalType === 'custom') updateEndDate();

        $: totalPrice = kayak ? (
                rentalType === '2-3h' ? kayak.price_2_3h :
                rentalType === '1day' ? kayak.price_1day :
                rentalType === 'weekend' ? kayak.price_weekend :
                kayak.price_per_day * customDays
        ) : 0;

        async function handleSubmit() {
                error = '';
                try {
                        const startDateTime = new Date(`${startDate}T${startTime}`);
                        let endDateTime = new Date(`${startDate}T${startTime}`);
                        
                        if (rentalType === '2-3h') {
                                endDateTime.setHours(startDateTime.getHours() + 3);
                        } else if (rentalType === '1day') {
                                endDateTime.setDate(startDateTime.getDate() + 1);
                        } else if (rentalType === 'weekend') {
                                endDateTime.setDate(startDateTime.getDate() + 2);
                        } else {
                                endDateTime.setDate(startDateTime.getDate() + customDays);
                        }

                        const booking = await api.createBooking({
                                kayak_id: kayakId,
                                customer_name: customerName,
                                customer_email: customerEmail,
                                customer_phone: customerPhone,
                                start_date: startDateTime.toISOString(),
                                end_date: endDateTime.toISOString(),
                                rental_type: rentalType
                        });
                        
                        success = true;
                        setTimeout(() => {
                                goto('/');
                        }, 3000);
                } catch (e: any) {
                        error = e.message;
                }
        }
</script>

<div class="min-h-screen bg-gradient-to-br from-blue-50 to-cyan-100">
        <header class="bg-blue-600 text-white p-6 shadow-lg">
                <div class="max-w-4xl mx-auto">
                        <h1 class="text-3xl font-bold">Book a Kayak</h1>
                </div>
        </header>

        <main class="max-w-4xl mx-auto p-6">
                {#if loading}
                        <div class="text-center py-12">
                                <p class="text-gray-600">Loading...</p>
                        </div>
                {:else if success}
                        <div class="bg-green-100 border border-green-400 text-green-700 px-4 py-3 rounded">
                                <h2 class="text-xl font-bold mb-2">Booking Successful!</h2>
                                <p>Your booking has been created. Redirecting to home page...</p>
                        </div>
                {:else if kayak}
                        <div class="bg-white rounded-lg shadow-lg p-6">
                                {#if error}
                                        <div class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
                                                {error}
                                        </div>
                                {/if}

                                <div class="mb-6">
                                        <h2 class="text-2xl font-bold">{kayak.name}</h2>
                                        {#if kayak.kayak_type}
                                                <p class="text-gray-600">{kayak.kayak_type}</p>
                                        {/if}
                                </div>

                                <form on:submit|preventDefault={handleSubmit}>
                                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
                                                <div>
                                                        <label class="block text-sm font-medium mb-1">Your Name *</label>
                                                        <input
                                                                type="text"
                                                                bind:value={customerName}
                                                                required
                                                                class="w-full px-4 py-2 border rounded focus:ring-2 focus:ring-blue-500"
                                                        />
                                                </div>
                                                <div>
                                                        <label class="block text-sm font-medium mb-1">Email *</label>
                                                        <input
                                                                type="email"
                                                                bind:value={customerEmail}
                                                                required
                                                                class="w-full px-4 py-2 border rounded focus:ring-2 focus:ring-blue-500"
                                                        />
                                                </div>
                                                <div class="md:col-span-2">
                                                        <label class="block text-sm font-medium mb-1">Phone</label>
                                                        <input
                                                                type="tel"
                                                                bind:value={customerPhone}
                                                                class="w-full px-4 py-2 border rounded focus:ring-2 focus:ring-blue-500"
                                                        />
                                                </div>
                                        </div>

                                        <div class="mb-6">
                                                <label class="block text-sm font-medium mb-2">Rental Type *</label>
                                                <div class="grid grid-cols-2 md:grid-cols-4 gap-2">
                                                        <label class="flex items-center p-3 border rounded cursor-pointer {rentalType === '2-3h' ? 'bg-blue-100 border-blue-500' : ''}">
                                                                <input type="radio" bind:group={rentalType} value="2-3h" class="mr-2" />
                                                                <div>
                                                                        <div class="font-semibold">2-3 Hours</div>
                                                                        <div class="text-sm">${kayak.price_2_3h}</div>
                                                                </div>
                                                        </label>
                                                        <label class="flex items-center p-3 border rounded cursor-pointer {rentalType === '1day' ? 'bg-blue-100 border-blue-500' : ''}">
                                                                <input type="radio" bind:group={rentalType} value="1day" class="mr-2" />
                                                                <div>
                                                                        <div class="font-semibold">1 Day</div>
                                                                        <div class="text-sm">${kayak.price_1day}</div>
                                                                </div>
                                                        </label>
                                                        <label class="flex items-center p-3 border rounded cursor-pointer {rentalType === 'weekend' ? 'bg-blue-100 border-blue-500' : ''}">
                                                                <input type="radio" bind:group={rentalType} value="weekend" class="mr-2" />
                                                                <div>
                                                                        <div class="font-semibold">Weekend</div>
                                                                        <div class="text-sm">${kayak.price_weekend}</div>
                                                                </div>
                                                        </label>
                                                        <label class="flex items-center p-3 border rounded cursor-pointer {rentalType === 'custom' ? 'bg-blue-100 border-blue-500' : ''}">
                                                                <input type="radio" bind:group={rentalType} value="custom" class="mr-2" />
                                                                <div>
                                                                        <div class="font-semibold">Custom</div>
                                                                        <div class="text-sm">${kayak.price_per_day}/day</div>
                                                                </div>
                                                        </label>
                                                </div>
                                        </div>

                                        {#if rentalType === 'custom'}
                                                <div class="mb-6">
                                                        <label class="block text-sm font-medium mb-1">Number of Days</label>
                                                        <input
                                                                type="number"
                                                                min="1"
                                                                bind:value={customDays}
                                                                class="w-full px-4 py-2 border rounded focus:ring-2 focus:ring-blue-500"
                                                        />
                                                </div>
                                        {/if}

                                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
                                                <div>
                                                        <label class="block text-sm font-medium mb-1">Start Date *</label>
                                                        <input
                                                                type="date"
                                                                bind:value={startDate}
                                                                required
                                                                class="w-full px-4 py-2 border rounded focus:ring-2 focus:ring-blue-500"
                                                        />
                                                </div>
                                                {#if rentalType === '2-3h'}
                                                        <div>
                                                                <label class="block text-sm font-medium mb-1">Start Time *</label>
                                                                <input
                                                                        type="time"
                                                                        bind:value={startTime}
                                                                        required
                                                                        class="w-full px-4 py-2 border rounded focus:ring-2 focus:ring-blue-500"
                                                                />
                                                        </div>
                                                {:else}
                                                        <div>
                                                                <label class="block text-sm font-medium mb-1">End Date</label>
                                                                <input
                                                                        type="date"
                                                                        value={endDate}
                                                                        disabled
                                                                        class="w-full px-4 py-2 border rounded bg-gray-100"
                                                                />
                                                        </div>
                                                {/if}
                                        </div>

                                        <div class="bg-blue-50 p-4 rounded mb-6">
                                                <div class="flex justify-between items-center">
                                                        <span class="text-lg font-semibold">Total Price:</span>
                                                        <span class="text-2xl font-bold text-blue-600">${totalPrice.toFixed(2)}</span>
                                                </div>
                                        </div>

                                        <div class="flex gap-4">
                                                <button
                                                        type="submit"
                                                        class="flex-1 bg-green-600 text-white py-3 px-6 rounded-lg hover:bg-green-700 transition font-semibold"
                                                >
                                                        Confirm Booking
                                                </button>
                                                <button
                                                        type="button"
                                                        on:click={() => goto('/')}
                                                        class="flex-1 bg-gray-300 py-3 px-6 rounded-lg hover:bg-gray-400 transition"
                                                >
                                                        Cancel
                                                </button>
                                        </div>
                                </form>
                        </div>
                {/if}
        </main>
</div>
