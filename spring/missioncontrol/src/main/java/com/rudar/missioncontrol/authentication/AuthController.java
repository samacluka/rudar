package com.rudar.missioncontrol.authentication;

import com.rudar.missioncontrol.models.entities.Role;
import com.rudar.missioncontrol.models.entities.User;
import com.rudar.missioncontrol.repositories.RolesRepository;
import com.rudar.missioncontrol.repositories.UsersRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.annotation.Secured;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;

import java.util.Date;
import java.util.List;
import java.util.Objects;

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
    public ResponseEntity<AuthResponse> authenticate(@RequestBody AuthRequest request) {
        try {
            authManager.authenticate(
                    new UsernamePasswordAuthenticationToken(request.getUsername(), request.getPassword())
            );

            final User user = usersRepository.findByUserNameAndIsDeletedFalse(request.getUsername()).orElseThrow(() -> new IllegalStateException("User authenticated, but subsequently not found"));
            final String token = jwtService.generateToken(user.getUserName());
            final Date tokenExpiryDate = jwtService.getExpiry(token);
            final long millisecondsToExpiry = Math.abs((new Date().getTime()) - (tokenExpiryDate != null ? tokenExpiryDate.getTime() : 0));
            return ResponseEntity.ok(new AuthResponse(user, token, millisecondsToExpiry));
        } catch (BadCredentialsException | IllegalStateException e) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).build();
        }
    }

    @Secured("ADMIN")
    @GetMapping("users")
    public ResponseEntity<List<User>> getAllUsers(){
        return ResponseEntity.ok(usersRepository.findByIsDeletedFalse());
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

    @Secured({"ADMIN", "STANDARD"})
    @PutMapping
    public ResponseEntity<User> changePassword(@RequestHeader(value="Authorization") String authHeader, @RequestBody User user){
        if(authHeader == null) return ResponseEntity.badRequest().build();

        String token = authHeader.substring(7);
        if(user.getUserName() == null || !Objects.equals(user.getUserName(), jwtService.extractUsername(token))){
            return ResponseEntity.status(HttpStatus.FORBIDDEN).build();
        }

        User oldUser = usersRepository.findById(user.getId()).orElse(null);
        if(oldUser == null) return ResponseEntity.notFound().build();

        oldUser.setPasswordHash(passwordEncoder.encode(user.getPasswordHash()));
        return ResponseEntity.ok(usersRepository.save(oldUser));
    }

    @Secured("ADMIN")
    @DeleteMapping
    public ResponseEntity<Void> deleteUserById(@RequestBody Long userId){
        usersRepository.softDelete(userId);
        return ResponseEntity.ok().build();
    }
}


