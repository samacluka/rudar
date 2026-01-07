< [Table of Contents](./usage.md)

# Users

The Mission Control application includes a comprehensive user management system accessible through the toolbar menu. User management features are available to administrators and allow for secure access control to the ETL orchestrator system.

## User Roles

The system supports two primary user roles:

### Admin
- Full access to all system features
- Can manage other users (add, remove, change passwords)

### Standard
- Cannot manage other users
- Can access reports and run batches

## Add New User

Administrators can add new users through the user management menu:

1. **Access**: Click the user menu in the toolbar and select "Add New User"
2. **Required Information**:
   - **First Name**: User's given name
   - **Last Name**: User's family name
   - **Username**: Unique identifier for login (case-sensitive)
   - **Password**: Initial password for the account
   - **Role**: Select either Admin or Standard from the dropdown

3. **Validation**: All fields are required and must be completed before the user can be created
4. **Confirmation**: Success message appears when the user is created successfully
5. **Initial Login**: New users can immediately log in with their credentials

## Delete User

Administrators can remove users from the system:

1. **Access**: Click the user menu and select "Remove User"
2. **User Selection**: Choose the user to remove from the dropdown list
3. **Confirmation**: Confirm the deletion to prevent accidental removal
4. **Impact**: Deleted users cannot log in and lose access to all system features
5. **Safety**: Current user cannot delete themselves

## Change Password

Users can change their own password, and administrators can change any user's password:

### Self-Service Password Change
1. **Access**: Click the user menu and select "Change Password"
2. **Current Password**: Enter the existing password for verification
3. **New Password**: Enter the desired new password
4. **Confirm Password**: Re-enter the new password to confirm
5. **Validation**: Passwords must match and meet security requirements

### Admin Password Reset
1. **Access**: Administrators can access password change for any user
2. **No Current Password Required**: Admins don't need the user's current password
3. **Immediate Effect**: New password takes effect immediately
4. **User Notification**: User should be notified of the password change

## Logout

Secure logout functionality that properly terminates the user session:

1. **Access**: Click the user menu and select "Logout"
2. **Session Termination**: All session data is cleared
3. **Redirect**: User is redirected to the login page
4. **Security**: Authentication tokens are invalidated
5. **Next Page**: Optionally redirects to the previously accessed page after login

## Security Features

### Authentication
- **Session-based Authentication**: Secure session management
- **Token Validation**: Regular validation of authentication tokens
- **Auto-logout**: Sessions expire after inactivity
- **Route Protection**: All routes require valid authentication

### Authorization
- **Role-based Access**: Different features available based on user role
- **Route Guards**: Angular guards prevent unauthorized access
- **Component-level Security**: UI elements hidden based on permissions
- **API Security**: Backend validates all requests

### Password Security
- **Hashed Storage**: Passwords are securely hashed in the database
- **Strong Passwords**: Recommended to use complex passwords
- **Regular Updates**: Users should change passwords periodically
- **Admin Override**: Administrators can reset forgotten passwords

## User Menu Access

![Users Menu](./imgs/user_menu.png)

The user management menu is located in the top-right toolbar and displays:
- **Current User**: Shows the logged-in user's full name
- **Role-based Options**: Menu items appear based on user role
- **Quick Access**: Immediate access to password change and logout
- **Admin Functions**: User management options for administrators

## Best Practices

### For Administrators
- Create strong initial passwords for new users
- Remove inactive users to maintain security
- Regularly review user access levels
- Use the "Remove User" feature carefully as it cannot be undone

### For All Users
- Change passwords regularly
- Use unique, strong passwords
- Log out when finished using the system
- Report any security concerns to administrators

### Account Management
- Keep user information up to date
- Request role changes through administrators
- Use the "Change Password" feature rather than requesting resets
- Contact administrators for account lockouts or forgotten passwords