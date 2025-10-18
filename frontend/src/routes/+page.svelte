<script lang="ts">
        import { onMount } from 'svelte';
        import { api } from '$lib/api';
        import { goto } from '$app/navigation';

        let kayaks: any[] = [];
        let selectedKayak: any = null;
        let loading = true;
        let error = '';

        onMount(async () => {
                try {
                        kayaks = await api.getKayaks();
                } catch (e: any) {
                        error = e.message;
                } finally {
                        loading = false;
                }
        });

        function showKayakDetails(kayak: any) {
                selectedKayak = kayak;
        }

        function closeDetails() {
                selectedKayak = null;
        }

        function bookKayak(kayakId: number) {
                goto(`/book/${kayakId}`);
        }
</script>

<div class="min-h-screen bg-gradient-to-br from-blue-50 to-cyan-100">
        <header class="bg-blue-600 text-white p-6 shadow-lg">
                <div class="max-w-7xl mx-auto">
                        <h1 class="text-4xl font-bold">Kayak Rentals</h1>
                        <p class="text-blue-100 mt-2">Book your adventure on the water</p>
                </div>
                <div class="max-w-7xl mx-auto mt-4">
                        <a href="/admin" class="text-sm text-blue-100 hover:text-white">Admin Login</a>
                </div>
        </header>

        <main class="max-w-7xl mx-auto p-6">
                {#if loading}
                        <div class="text-center py-12">
                                <p class="text-gray-600">Loading kayaks...</p>
                        </div>
                {:else if error}
                        <div class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
                                {error}
                        </div>
                {:else if kayaks.length === 0}
                        <div class="bg-yellow-100 border border-yellow-400 text-yellow-700 px-4 py-3 rounded">
                                No kayaks available at the moment.
                        </div>
                {:else}
                        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                                {#each kayaks as kayak}
                                        <div class="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow">
                                                {#if kayak.image_url}
                                                        <img src={kayak.image_url} alt={kayak.name} class="w-full h-48 object-cover" />
                                                {:else}
                                                        <div class="w-full h-48 bg-gradient-to-br from-blue-400 to-cyan-500 flex items-center justify-center">
                                                                <span class="text-white text-4xl">🛶</span>
                                                        </div>
                                                {/if}
                                                <div class="p-4">
                                                        <h3 class="text-xl font-bold text-gray-800">{kayak.name}</h3>
                                                        {#if kayak.kayak_type}
                                                                <p class="text-sm text-gray-600">{kayak.kayak_type}</p>
                                                        {/if}
                                                        {#if kayak.description}
                                                                <p class="text-gray-700 mt-2 line-clamp-2">{kayak.description}</p>
                                                        {/if}
                                                        <div class="mt-4 space-y-1 text-sm">
                                                                <p><span class="font-semibold">2-3 hours:</span> ${kayak.price_2_3h}</p>
                                                                <p><span class="font-semibold">1 day:</span> ${kayak.price_1day}</p>
                                                                <p><span class="font-semibold">Weekend:</span> ${kayak.price_weekend}</p>
                                                        </div>
                                                        <div class="mt-4 flex gap-2">
                                                                <button
                                                                        on:click={() => showKayakDetails(kayak)}
                                                                        class="flex-1 bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600 transition"
                                                                >
                                                                        Details
                                                                </button>
                                                                <button
                                                                        on:click={() => bookKayak(kayak.id)}
                                                                        class="flex-1 bg-green-500 text-white px-4 py-2 rounded hover:bg-green-600 transition"
                                                                >
                                                                        Book Now
                                                                </button>
                                                        </div>
                                                </div>
                                        </div>
                                {/each}
                        </div>
                {/if}
        </main>

        {#if selectedKayak}
                <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50" on:click={closeDetails}>
                        <div class="bg-white rounded-lg max-w-2xl w-full max-h-[90vh] overflow-y-auto" on:click={(e) => e.stopPropagation()}>
                                <div class="p-6">
                                        <div class="flex justify-between items-start mb-4">
                                                <h2 class="text-2xl font-bold text-gray-800">{selectedKayak.name}</h2>
                                                <button on:click={closeDetails} class="text-gray-500 hover:text-gray-700 text-2xl">&times;</button>
                                        </div>
                                        
                                        {#if selectedKayak.image_url}
                                                <img src={selectedKayak.image_url} alt={selectedKayak.name} class="w-full h-64 object-cover rounded-lg mb-4" />
                                        {/if}

                                        {#if selectedKayak.description}
                                                <p class="text-gray-700 mb-4">{selectedKayak.description}</p>
                                        {/if}

                                        <div class="grid grid-cols-2 gap-4 mb-4">
                                                {#if selectedKayak.kayak_type}
                                                        <div><span class="font-semibold">Type:</span> {selectedKayak.kayak_type}</div>
                                                {/if}
                                                {#if selectedKayak.capacity}
                                                        <div><span class="font-semibold">Capacity:</span> {selectedKayak.capacity} person(s)</div>
                                                {/if}
                                                {#if selectedKayak.length}
                                                        <div><span class="font-semibold">Length:</span> {selectedKayak.length} ft</div>
                                                {/if}
                                                {#if selectedKayak.width}
                                                        <div><span class="font-semibold">Width:</span> {selectedKayak.width} ft</div>
                                                {/if}
                                                {#if selectedKayak.weight}
                                                        <div><span class="font-semibold">Weight:</span> {selectedKayak.weight} lbs</div>
                                                {/if}
                                                {#if selectedKayak.material}
                                                        <div><span class="font-semibold">Material:</span> {selectedKayak.material}</div>
                                                {/if}
                                                {#if selectedKayak.skill_level}
                                                        <div><span class="font-semibold">Skill Level:</span> {selectedKayak.skill_level}</div>
                                                {/if}
                                        </div>

                                        <div class="border-t pt-4 mb-4">
                                                <h3 class="font-bold text-lg mb-2">Rental Rates</h3>
                                                <div class="space-y-2">
                                                        <p><span class="font-semibold">2-3 hours:</span> ${selectedKayak.price_2_3h}</p>
                                                        <p><span class="font-semibold">1 day:</span> ${selectedKayak.price_1day}</p>
                                                        <p><span class="font-semibold">Weekend:</span> ${selectedKayak.price_weekend}</p>
                                                        <p><span class="font-semibold">Per day (custom):</span> ${selectedKayak.price_per_day}</p>
                                                </div>
                                        </div>

                                        <button
                                                on:click={() => bookKayak(selectedKayak.id)}
                                                class="w-full bg-green-500 text-white px-6 py-3 rounded-lg hover:bg-green-600 transition font-semibold"
                                        >
                                                Book This Kayak
                                        </button>
                                </div>
                        </div>
                </div>
        {/if}
</div>

<style>
        .line-clamp-2 {
                display: -webkit-box;
                -webkit-line-clamp: 2;
                -webkit-box-orient: vertical;
                overflow: hidden;
        }
</style>
