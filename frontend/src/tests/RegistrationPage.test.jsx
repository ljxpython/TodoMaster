import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import RegistrationPage from '../pages/RegistrationPage';
import { authApi } from '../api/auth';

// Mock the auth API
vi.mock('../api/auth', () => ({
  authApi: {
    register: vi.fn()
  }
}));

// Mock react-router-dom navigate
const mockNavigate = vi.fn();
vi.mock('react-router-dom', async () => {
  const actual = await vi.importActual('react-router-dom');
  return {
    ...actual,
    useNavigate: () => mockNavigate
  };
});

const renderRegistrationPage = () => {
  return render(
    <BrowserRouter>
      <RegistrationPage />
    </BrowserRouter>
  );
};

describe('RegistrationPage', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('renders registration form correctly', () => {
    renderRegistrationPage();
    
    expect(screen.getByText('Create your account')).toBeInTheDocument();
    expect(screen.getByLabelText(/Full Name/)).toBeInTheDocument();
    expect(screen.getByLabelText(/Email Address/)).toBeInTheDocument();
    expect(screen.getByLabelText(/Password/)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Create Account/ })).toBeInTheDocument();
  });

  it('validates email format', async () => {
    renderRegistrationPage();
    
    const emailInput = screen.getByLabelText(/Email Address/);
    const submitButton = screen.getByRole('button', { name: /Create Account/ });
    
    fireEvent.change(emailInput, { target: { value: 'invalid-email' } });
    fireEvent.click(submitButton);
    
    await waitFor(() => {
      expect(screen.getByText(/Please enter a valid email address/)).toBeInTheDocument();
    });
  });

  it('validates password length', async () => {
    renderRegistrationPage();
    
    const passwordInput = screen.getByLabelText(/Password/);
    const submitButton = screen.getByRole('button', { name: /Create Account/ });
    
    fireEvent.change(passwordInput, { target: { value: 'short' } });
    fireEvent.click(submitButton);
    
    await waitFor(() => {
      expect(screen.getByText(/Password must be at least 8 characters long/)).toBeInTheDocument();
    });
  });

  it('validates full name is required', async () => {
    renderRegistrationPage();
    
    const fullNameInput = screen.getByLabelText(/Full Name/);
    const submitButton = screen.getByRole('button', { name: /Create Account/ });
    
    fireEvent.change(fullNameInput, { target: { value: '' } });
    fireEvent.click(submitButton);
    
    await waitFor(() => {
      expect(screen.getByText(/Full name is required/)).toBeInTheDocument();
    });
  });

  it('submits form with valid data', async () => {
    authApi.register.mockResolvedValue({ 
      success: true, 
      data: { id: 1, email: 'test@example.com', full_name: 'Test User' } 
    });
    
    renderRegistrationPage();
    
    const fullNameInput = screen.getByLabelText(/Full Name/);
    const emailInput = screen.getByLabelText(/Email Address/);
    const passwordInput = screen.getByLabelText(/Password/);
    const submitButton = screen.getByRole('button', { name: /Create Account/ });
    
    fireEvent.change(fullNameInput, { target: { value: 'Test User' } });
    fireEvent.change(emailInput, { target: { value: 'test@example.com' } });
    fireEvent.change(passwordInput, { target: { value: 'validpassword123' } });
    fireEvent.click(submitButton);
    
    await waitFor(() => {
      expect(authApi.register).toHaveBeenCalledWith({
        email: 'test@example.com',
        password: 'validpassword123',
        full_name: 'Test User'
      });
    });
    
    await waitFor(() => {
      expect(screen.getByText(/Registration successful!/)).toBeInTheDocument();
    });
  });

  it('displays error message on registration failure', async () => {
    authApi.register.mockResolvedValue({ 
      success: false, 
      error: 'Email already registered' 
    });
    
    renderRegistrationPage();
    
    const fullNameInput = screen.getByLabelText(/Full Name/);
    const emailInput = screen.getByLabelText(/Email Address/);
    const passwordInput = screen.getByLabelText(/Password/);
    const submitButton = screen.getByRole('button', { name: /Create Account/ });
    
    fireEvent.change(fullNameInput, { target: { value: 'Test User' } });
    fireEvent.change(emailInput, { target: { value: 'existing@example.com' } });
    fireEvent.change(passwordInput, { target: { value: 'validpassword123' } });
    fireEvent.click(submitButton);
    
    await waitFor(() => {
      expect(screen.getByText(/Email already registered/)).toBeInTheDocument();
    });
  });

  it('shows loading state during submission', async () => {
    authApi.register.mockImplementation(() => new Promise(resolve => setTimeout(resolve, 100)));
    
    renderRegistrationPage();
    
    const fullNameInput = screen.getByLabelText(/Full Name/);
    const emailInput = screen.getByLabelText(/Email Address/);
    const passwordInput = screen.getByLabelText(/Password/);
    const submitButton = screen.getByRole('button', { name: /Create Account/ });
    
    fireEvent.change(fullNameInput, { target: { value: 'Test User' } });
    fireEvent.change(emailInput, { target: { value: 'test@example.com' } });
    fireEvent.change(passwordInput, { target: { value: 'validpassword123' } });
    fireEvent.click(submitButton);
    
    expect(screen.getByText(/Creating Account.../)).toBeInTheDocument();
    expect(submitButton).toBeDisabled();
  });

  it('clears errors when user starts typing', async () => {
    renderRegistrationPage();
    
    const emailInput = screen.getByLabelText(/Email Address/);
    const submitButton = screen.getByRole('button', { name: /Create Account/ });
    
    // First trigger error
    fireEvent.change(emailInput, { target: { value: 'invalid-email' } });
    fireEvent.click(submitButton);
    
    await waitFor(() => {
      expect(screen.getByText(/Please enter a valid email address/)).toBeInTheDocument();
    });
    
    // Then clear error by typing
    fireEvent.change(emailInput, { target: { value: 'valid@example.com' } });
    
    await waitFor(() => {
      expect(screen.queryByText(/Please enter a valid email address/)).not.toBeInTheDocument();
    });
  });
});