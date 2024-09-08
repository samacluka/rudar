package com.mine.planning.authentication;

import com.mine.planning.models.entities.Role;
import com.mine.planning.models.entities.User;
import com.mine.planning.repositories.RolesRepository;
import com.mine.planning.repositories.UsersRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.annotation.Secured;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    @Autowired
    private RolesRepository rolesRepository;

    @Autowired
    private UsersRepository usersRepository;

    @Autowired
    private AuthenticationManager authManager;

    @Autowired
    private JwtService jwtService;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @PostMapping("/login")
    public ResponseEntity<AuthResponse> authenticate(@RequestBody AuthRequest request) throws Exception {
        try {
            authManager.authenticate(
                    new UsernamePasswordAuthenticationToken(request.getUsername(), request.getPassword())
            );

            final User user = usersRepository.findByUserNameAndDeletedAtIsNull(request.getUsername()).orElseThrow(() -> new IllegalStateException("User authenticated, but subsequently not found"));
            final String token = jwtService.generateToken(request.getUsername());
            return ResponseEntity.ok(new AuthResponse(user, token, jwtService.getExpiry(token)));
        } catch (BadCredentialsException | IllegalStateException e) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).build();
        }
    }

    @Secured("ADMIN")
    @GetMapping("users")
    public ResponseEntity<List<User>> getAllUsers(){
        return ResponseEntity.ok(usersRepository.findByDeletedAtIsNull());
    }

    @Secured("ADMIN")
    @GetMapping("roles")
    public ResponseEntity<List<Role>> getAllRoles(){
        return ResponseEntity.ok(rolesRepository.findAll());
    }

    @Secured("ADMIN")
    @PostMapping
    public ResponseEntity<User> addNewUser(@RequestBody User user){
        user.setPasswordHash(passwordEncoder.encode(user.getPasswordHash()));
        return ResponseEntity.ok(usersRepository.save(user));
    }

    @Secured("ADMIN")
    @DeleteMapping
    public ResponseEntity<Void> deleteUserById(@RequestBody Long userId){
        usersRepository.softDelete(userId);
        return ResponseEntity.ok().build();
    }
}


