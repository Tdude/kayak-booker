<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$lib/api';
	import { user, isAuthenticated, logout, loadUser } from '$lib/stores';
	import { goto } from '$app/navigation';

	let kayaks: any[] = [];
	let bookings: any[] = [];
	let activeTab = 'kayaks';
	let showKayakForm = false;
	let editingKayak: any = null;
	let loading = true;
	let error = '';

	let kayakForm = {
		name: '',
		kayak_type: '',
		description: '',
		capacity: 1,
		length: 0,
		width: 0,
		weight: 0,
		material: '',
		skill_level: '',
		price_2_3h: 0,
		price_1day: 0,
		price_weekend: 0,
		price_per_day: 0
	};

	let imageFile: File | null = null;

	onMount(async () => {
		loadUser();
		if (!$isAuthenticated || !$user?.is_admin) {
			goto('/admin');
			return;
		}
		await loadData();
	});

	async function loadData() {
		try {
			[kayaks, bookings] = await Promise.all([
				api.getKayaks(),
				api.getBookings()
			]);
		} catch (e: any) {
			error = e.message;
		} finally {
			loading = false;
		}
	}

	function resetForm() {
		kayakForm = {
			name: '',
			kayak_type: '',
			description: '',
			capacity: 1,
			length: 0,
			width: 0,
			weight: 0,
			material: '',
			skill_level: '',
			price_2_3h: 0,
			price_1day: 0,
			price_weekend: 0,
			price_per_day: 0
		};
		imageFile = null;
		editingKayak = null;
	}

	function openKayakForm() {
		resetForm();
		showKayakForm = true;
	}

	function editKayak(kayak: any) {
		editingKayak = kayak;
		kayakForm = { ...kayak };
		showKayakForm = true;
	}

	async function saveKayak() {
		try {
			let savedKayak;
			if (editingKayak) {
				savedKayak = await api.updateKayak(editingKayak.id, kayakForm);
			} else {
				savedKayak = await api.createKayak(kayakForm);
			}

			if (imageFile) {
				await api.uploadKayakImage(savedKayak.id, imageFile);
			}

			showKayakForm = false;
			resetForm();
			await loadData();
		} catch (e: any) {
			error = e.message;
		}
	}

	async function deleteKayak(id: number) {
		if (confirm('Are you sure you want to delete this kayak?')) {
			try {
				await api.deleteKayak(id);
				await loadData();
			} catch (e: any) {
				error = e.message;
			}
		}
	}

	function handleFileChange(e: Event) {
		const target = e.target as HTMLInputElement;
		if (target.files && target.files.length > 0) {
			imageFile = target.files[0];
		}
	}

	function handleLogout() {
		logout();
		goto('/');
	}
</script>

<div class="min-h-screen bg-gray-100">
	<header class="bg-blue-600 text-white p-4 shadow">
		<div class="max-w-7xl mx-auto flex justify-between items-center">
			<h1 class="text-2xl font-bold">Admin Dashboard</h1>
			<div class="flex gap-4">
				<span>Welcome, {$user?.full_name || $user?.email}</span>
				<button on:click={handleLogout} class="text-blue-100 hover:text-white">Logout</button>
			</div>
		</div>
	</header>

	<nav class="bg-white shadow-sm">
		<div class="max-w-7xl mx-auto px-4">
			<div class="flex gap-4">
				<button
					on:click={() => activeTab = 'kayaks'}
					class="py-4 px-6 border-b-2 {activeTab === 'kayaks' ? 'border-blue-600 text-blue-600' : 'border-transparent text-gray-600'}"
				>
					Kayaks
				</button>
				<button
					on:click={() => activeTab = 'bookings'}
					class="py-4 px-6 border-b-2 {activeTab === 'bookings' ? 'border-blue-600 text-blue-600' : 'border-transparent text-gray-600'}"
				>
					Bookings
				</button>
			</div>
		</div>
	</nav>

	<main class="max-w-7xl mx-auto p-6">
		{#if error}
			<div class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
				{error}
				<button on:click={() => error = ''} class="float-right">&times;</button>
			</div>
		{/if}

		{#if activeTab === 'kayaks'}
			<div class="mb-6">
				<button
					on:click={openKayakForm}
					class="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700"
				>
					Add New Kayak
				</button>
			</div>

			<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
				{#each kayaks as kayak}
					<div class="bg-white rounded-lg shadow p-4">
						{#if kayak.image_url}
							<img src={kayak.image_url} alt={kayak.name} class="w-full h-32 object-cover rounded mb-2" />
						{/if}
						<h3 class="font-bold text-lg">{kayak.name}</h3>
						<p class="text-sm text-gray-600">{kayak.kayak_type || 'N/A'}</p>
						<div class="mt-2 text-sm">
							<p>2-3h: ${kayak.price_2_3h}</p>
							<p>1 day: ${kayak.price_1day}</p>
						</div>
						<div class="mt-4 flex gap-2">
							<button
								on:click={() => editKayak(kayak)}
								class="flex-1 bg-yellow-500 text-white px-3 py-1 rounded hover:bg-yellow-600"
							>
								Edit
							</button>
							<button
								on:click={() => deleteKayak(kayak.id)}
								class="flex-1 bg-red-500 text-white px-3 py-1 rounded hover:bg-red-600"
							>
								Delete
							</button>
						</div>
					</div>
				{/each}
			</div>
		{/if}

		{#if activeTab === 'bookings'}
			<div class="bg-white rounded-lg shadow overflow-hidden">
				<table class="min-w-full divide-y divide-gray-200">
					<thead class="bg-gray-50">
						<tr>
							<th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">ID</th>
							<th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Customer</th>
							<th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Kayak</th>
							<th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Dates</th>
							<th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Price</th>
							<th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Status</th>
						</tr>
					</thead>
					<tbody class="bg-white divide-y divide-gray-200">
						{#each bookings as booking}
							<tr>
								<td class="px-6 py-4 whitespace-nowrap text-sm">{booking.id}</td>
								<td class="px-6 py-4 whitespace-nowrap">
									<div class="text-sm font-medium text-gray-900">{booking.customer_name}</div>
									<div class="text-sm text-gray-500">{booking.customer_email}</div>
								</td>
								<td class="px-6 py-4 whitespace-nowrap text-sm">{booking.kayak.name}</td>
								<td class="px-6 py-4 whitespace-nowrap text-sm">
									{new Date(booking.start_date).toLocaleDateString()} - {new Date(booking.end_date).toLocaleDateString()}
								</td>
								<td class="px-6 py-4 whitespace-nowrap text-sm">${booking.total_price}</td>
								<td class="px-6 py-4 whitespace-nowrap">
									<span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full {booking.payment_status === 'completed' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'}">
										{booking.payment_status}
									</span>
								</td>
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
		{/if}
	</main>
</div>

{#if showKayakForm}
	<div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
		<div class="bg-white rounded-lg max-w-2xl w-full max-h-[90vh] overflow-y-auto">
			<div class="p-6">
				<h2 class="text-2xl font-bold mb-4">{editingKayak ? 'Edit' : 'Add'} Kayak</h2>
				
				<form on:submit|preventDefault={saveKayak}>
					<div class="grid grid-cols-2 gap-4">
						<div>
							<label class="block text-sm font-medium mb-1">Name *</label>
							<input type="text" bind:value={kayakForm.name} required class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Type</label>
							<input type="text" bind:value={kayakForm.kayak_type} class="w-full px-3 py-2 border rounded" />
						</div>
						<div class="col-span-2">
							<label class="block text-sm font-medium mb-1">Description</label>
							<textarea bind:value={kayakForm.description} rows="3" class="w-full px-3 py-2 border rounded"></textarea>
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Capacity</label>
							<input type="number" bind:value={kayakForm.capacity} class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Length (ft)</label>
							<input type="number" step="0.1" bind:value={kayakForm.length} class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Width (ft)</label>
							<input type="number" step="0.1" bind:value={kayakForm.width} class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Weight (lbs)</label>
							<input type="number" step="0.1" bind:value={kayakForm.weight} class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Material</label>
							<input type="text" bind:value={kayakForm.material} class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Skill Level</label>
							<select bind:value={kayakForm.skill_level} class="w-full px-3 py-2 border rounded">
								<option value="">Select...</option>
								<option value="Beginner">Beginner</option>
								<option value="Intermediate">Intermediate</option>
								<option value="Advanced">Advanced</option>
							</select>
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Price 2-3h *</label>
							<input type="number" step="0.01" bind:value={kayakForm.price_2_3h} required class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Price 1 day *</label>
							<input type="number" step="0.01" bind:value={kayakForm.price_1day} required class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Price Weekend *</label>
							<input type="number" step="0.01" bind:value={kayakForm.price_weekend} required class="w-full px-3 py-2 border rounded" />
						</div>
						<div>
							<label class="block text-sm font-medium mb-1">Price Per Day *</label>
							<input type="number" step="0.01" bind:value={kayakForm.price_per_day} required class="w-full px-3 py-2 border rounded" />
						</div>
						<div class="col-span-2">
							<label class="block text-sm font-medium mb-1">Image</label>
							<input type="file" accept="image/*" on:change={handleFileChange} class="w-full px-3 py-2 border rounded" />
						</div>
					</div>

					<div class="mt-6 flex gap-4">
						<button type="submit" class="flex-1 bg-blue-600 text-white py-2 rounded hover:bg-blue-700">
							Save
						</button>
						<button type="button" on:click={() => showKayakForm = false} class="flex-1 bg-gray-300 py-2 rounded hover:bg-gray-400">
							Cancel
						</button>
					</div>
				</form>
			</div>
		</div>
	</div>
{/if}
