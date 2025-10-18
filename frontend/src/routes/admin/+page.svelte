<script lang="ts">
	import { onMount } from 'svelte';
	import { api } from '$lib/api';
	import { user, isAuthenticated, setUser, logout, loadUser } from '$lib/stores';
	import { goto } from '$app/navigation';

	let email = '';
	let password = '';
	let error = '';
	let loading = false;

	onMount(() => {
		loadUser();
		if ($isAuthenticated && $user?.is_admin) {
			goto('/admin/dashboard');
		}
	});

	async function handleLogin() {
		loading = true;
		error = '';
		try {
			const response = await api.login(email, password);
			if (response.user.is_admin) {
				setUser(response.user, response.access_token);
				goto('/admin/dashboard');
			} else {
				error = 'Admin access required';
			}
		} catch (e: any) {
			error = e.message;
		} finally {
			loading = false;
		}
	}
</script>

<div class="min-h-screen bg-gradient-to-br from-blue-50 to-cyan-100 flex items-center justify-center p-4">
	<div class="bg-white rounded-lg shadow-xl p-8 max-w-md w-full">
		<h1 class="text-3xl font-bold text-gray-800 mb-6">Admin Login</h1>
		
		{#if error}
			<div class="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
				{error}
			</div>
		{/if}

		<form on:submit|preventDefault={handleLogin}>
			<div class="mb-4">
				<label for="email" class="block text-gray-700 font-semibold mb-2">Email</label>
				<input
					type="email"
					id="email"
					bind:value={email}
					required
					class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
				/>
			</div>

			<div class="mb-6">
				<label for="password" class="block text-gray-700 font-semibold mb-2">Password</label>
				<input
					type="password"
					id="password"
					bind:value={password}
					required
					class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
				/>
			</div>

			<button
				type="submit"
				disabled={loading}
				class="w-full bg-blue-600 text-white py-2 px-4 rounded hover:bg-blue-700 transition disabled:opacity-50"
			>
				{loading ? 'Logging in...' : 'Login'}
			</button>
		</form>

		<div class="mt-6 text-center">
			<a href="/" class="text-blue-600 hover:text-blue-800">Back to Home</a>
		</div>
	</div>
</div>
