// Layout of the admin panel. The pages inside are client-side React and talk to the Python backend.
import '@/styles/admin.css';
import AdminShell from '@/components/admin/AdminShell';

export const metadata = { title: 'Admin | PhysicsTeach', robots: { index: false, follow: false } };

export default function AdminLayout({ children }) {
  return <AdminShell>{children}</AdminShell>;
}
