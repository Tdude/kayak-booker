import { writable } from 'svelte/store';

export const user = writable<any>(null);
export const isAuthenticated = writable<boolean>(false);

export function setUser(userData: any, token: string) {
  user.set(userData);
  isAuthenticated.set(true);
  localStorage.setItem('token', token);
  localStorage.setItem('user', JSON.stringify(userData));
}

export function logout() {
  user.set(null);
  isAuthenticated.set(false);
  localStorage.removeItem('token');
  localStorage.removeItem('user');
}

export function loadUser() {
  const token = localStorage.getItem('token');
  const userData = localStorage.getItem('user');
  
  if (token && userData) {
    user.set(JSON.parse(userData));
    isAuthenticated.set(true);
  }
}
